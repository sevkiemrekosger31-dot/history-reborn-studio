
import os
from release_clock import delivery, verified
import json
import sys
from pathlib import Path
from datetime import datetime, timezone
from editorial import BRAND, TAGS

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError


# HISTORY REBORN STUDIO
# Public YouTube Upload System

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]


def get_youtube(*,readonly=False):
    required = [
        "YOUTUBE_CLIENT_ID",
        "YOUTUBE_CLIENT_SECRET",
        "YOUTUBE_REFRESH_TOKEN",
    ]

    missing = [
        name for name in required
        if not os.getenv(name)
    ]

    if missing:
        raise RuntimeError(
            "Missing GitHub Secrets: " + ", ".join(missing)
        )

    credentials = Credentials(
        token=None,
        refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        scopes=['https://www.googleapis.com/auth/youtube.readonly'] if readonly else SCOPES,
    )

    credentials.refresh(Request())

    youtube = build(
        "youtube",
        "v3",
        credentials=credentials,
        cache_discovery=False,
    )

    return youtube


def load_metadata():
    metadata_path = Path(
        os.getenv(
            "VIDEO_METADATA",
            "output/metadata.json"
        )
    )

    if not metadata_path.is_file():
        raise FileNotFoundError('Missing episode metadata')

    data = json.loads(
        metadata_path.read_text(encoding="utf-8")
    )

    if not isinstance(data, dict):
        raise ValueError(
            "Metadata must be a JSON object."
        )

    return data


def verify_channel(youtube):
    expected_id = os.getenv(
        "YOUTUBE_CHANNEL_ID", ""
    ).strip()

    if not expected_id:
        raise RuntimeError(
            "YOUTUBE_CHANNEL_ID variable is missing."
        )

    response = youtube.channels().list(
        part="snippet",
        mine=True
    ).execute()

    channels = response.get("items", [])

    if not channels:
        raise RuntimeError(
            "No authorized YouTube channel found."
        )

    channel = channels[0]

    actual_id = channel["id"]
    actual_name = channel["snippet"]["title"]

    print("Authorized channel:", actual_name)
    print("Channel ID:", actual_id)

    if actual_id != expected_id:
        raise RuntimeError(
            "Wrong YouTube channel! Upload cancelled."
        )

    print("Channel verification successful.")


def upload_video(youtube, video_path, metadata, plan=None):
    title = metadata.get("title")
    description = metadata.get("description")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Missing episode title")
    title = title[:100]
    if not isinstance(description, str) or not description.strip() or len(description.encode()) > 5000:
        raise ValueError("Missing or invalid episode description")
    if os.getenv("AUTO_REVIEW_MODE") == "1":
        from editorial import describe
        from production import approved, SCRIPT
        episode = json.loads(SCRIPT.read_text(encoding="utf-8"))
        approved(episode)
        if title != episode['title'][:95] or description != describe(episode):
            raise ValueError("Metadata differs from the reviewed episode")

    tags = metadata.get(
        "tags",
        TAGS
    )

    if not isinstance(tags, list):
        tags = TAGS

    privacy = os.getenv(
        "YOUTUBE_PRIVACY", "public"
    ).strip().lower()

    if privacy not in ("public", "private", "unlisted"):
        raise ValueError(
            "Invalid YOUTUBE_PRIVACY value."
        )

    if Path('output/publication.json').exists():
        raise RuntimeError("Existing upload receipt. Review it before another submission.")
    if privacy == "public" and os.getenv("AUTO_REVIEW_MODE") == "1" and os.getenv("PLANNED_RELEASE") == "":
        raise RuntimeError("Missing production release key")
    plan = plan or delivery(privacy)
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": [str(tag) for tag in tags],
            "categoryId": "27",
            "defaultLanguage": "en",
        },
        "status": {
            **plan,
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": True,
        },
    }

    media = MediaFileUpload(
        str(video_path),
        mimetype="video/mp4",
        resumable=True,
        chunksize=8 * 1024 * 1024,
    )

    print("Starting YouTube upload...")
    print("Requested privacy:", privacy)

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media,
    )

    response = None

    while response is None:
        progress, response = request.next_chunk(num_retries=3)

        if progress:
            print(
                "Upload progress:",
                f"{int(progress.progress() * 100)}%"
            )

    video_id = response["id"]

    # Persist the receipt before doing anything optional. A CC error must never reupload.
    Path('output').mkdir(exist_ok=True)
    receipt = {'id':video_id, 'privacy':response.get('status',{}).get('privacyStatus','unknown'),
               'uploaded_at':datetime.now(timezone.utc).isoformat()}
    receipt['description_confirmed'] = ' '.join(str((response.get('snippet') or {}).get('description') or '').split()) == ' '.join(description.split())
    receipt.update(slot=os.getenv("PLANNED_RELEASE", ""),
                   publish_at=response.get("status", {}).get("publishAt"),
                   confirmed=verified(plan, response.get("status", {})))
    Path('output/publication.json').write_text(json.dumps(receipt,indent=2))
    if not receipt['description_confirmed']:
        print('::warning::YouTube did not confirm this description. Check the existing upload in Studio. Do not upload again.')
    if not receipt['confirmed']:
        raise RuntimeError("Check saved video ID. Visibility or publication time unconfirmed.")
    print('Upload confirmed:', video_id)
    if receipt['publish_at']:
        print("Verified YouTube publish time UTC:", receipt['publish_at'])
    print("Video URL:", f"https://youtu.be/{video_id}")
    print(
        "YouTube returned privacy:",
        response.get("status", {}).get(
            "privacyStatus", "not returned"
        )
    )


def attach_captions(video_id):
    """Only use scopes already granted by the owner. Never request new consent here."""
    path = Path('output/captions.en.srt')
    if not path.exists():
        return 'no_file'
    try:
        creds = Credentials(token=None,refresh_token=os.getenv('YOUTUBE_CAPTIONS_REFRESH_TOKEN')
                            or os.environ['YOUTUBE_REFRESH_TOKEN'],
                            token_uri='https://oauth2.googleapis.com/token',
                            client_id=os.environ['YOUTUBE_CLIENT_ID'],
                            client_secret=os.environ['YOUTUBE_CLIENT_SECRET'])
        creds.refresh(Request())
        scopes = set(creds.granted_scopes or [])
        if not scopes and not os.getenv('YOUTUBE_CAPTIONS_REFRESH_TOKEN'):
            return 'missing_scope'
        if scopes and not scopes.intersection({'https://www.googleapis.com/auth/youtube.force-ssl',
                                               'https://www.googleapis.com/auth/youtubepartner'}):
            return 'missing_scope'
        service=build('youtube','v3',credentials=creds,cache_discovery=False)
        verify_channel(service)
        service.captions().insert(part='snippet',
            body={'snippet':{'videoId':video_id,'language':'en','name':'English','isDraft':False}},
            media_body=MediaFileUpload(str(path),mimetype='application/octet-stream')).execute()
        return 'submitted'
    except HttpError as exc:
        return f'http_{exc.resp.status}'
    except Exception as exc:
        return 'unavailable_'+type(exc).__name__

def main():
    video_path = Path(
        os.getenv(
            "VIDEO_FILE",
            "output/history_short.mp4"
        )
    )

    if not video_path.is_file():
        raise FileNotFoundError(
            f"Video not found: {video_path}"
        )

    print(BRAND)
    print("Starting YouTube upload...")

    metadata = load_metadata()

    youtube = get_youtube()

    verify_channel(youtube)

    upload_video(youtube, video_path, metadata)
    receipt=json.loads(Path('output/publication.json').read_text())
    if os.getenv('HISTORY_UPLOAD_CAPTIONS')=='1':
        status=attach_captions(receipt['id'])
        Path('output/cc.json').write_text(json.dumps({'status':status}))
        if status!='submitted':
            print(f'::warning::CC status {status}. English SRT preserved in artifacts. Do not upload again.')
    if not receipt.get('publish_at') and receipt['privacy']!='unknown' and receipt['privacy']!=os.getenv('YOUTUBE_PRIVACY','public').lower():
        print('::warning::YouTube returned unexpected privacy. Review the receipt before taking any action.')


    if os.getenv('YOUTUBE_PRIVACY', 'public').lower() == 'public':
        from short_cover import attach
        attach(youtube, 'h', receipt['id'], video_path, metadata['title'])


if __name__ == "__main__":
    try:
        main()

    except HttpError as error:
        print("YouTube API error:", error)
        sys.exit(1)

    except Exception as error:
        print("Upload failed:", error)
        sys.exit(1)
