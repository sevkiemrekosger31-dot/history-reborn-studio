
import os
import json
import sys
from pathlib import Path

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


def get_youtube():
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
        scopes=SCOPES,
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
        print("Metadata not found. Using defaults.")
        return {}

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


def upload_video(youtube, video_path, metadata):
    title = str(
        metadata.get(
            "title",
            "History Reborn Studio #Shorts"
        )
    )[:100]

    description = str(
        metadata.get(
            "description",
            "Explore history through cinematic "
            "AI reconstructions.\n\n"
            "#History #HistoryReborn #Shorts"
        )
    )[:5000]

    tags = metadata.get(
        "tags",
        ["History", "HistoryReborn", "Shorts"]
    )

    if not isinstance(tags, list):
        tags = ["History", "HistoryReborn", "Shorts"]

    privacy = os.getenv(
        "YOUTUBE_PRIVACY", "public"
    ).strip().lower()

    if privacy not in ("public", "private", "unlisted"):
        raise ValueError(
            "Invalid YOUTUBE_PRIVACY value."
        )

    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": [str(tag) for tag in tags],
            "categoryId": "27",
            "defaultLanguage": "en",
        },
        "status": {
            "privacyStatus": privacy,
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
        progress, response = request.next_chunk()

        if progress:
            print(
                "Upload progress:",
                f"{int(progress.progress() * 100)}%"
            )

    video_id = response["id"]

    print("UPLOAD SUCCESSFUL")
    print("Video URL:", f"https://youtu.be/{video_id}")
    print(
        "YouTube returned privacy:",
        response.get("status", {}).get(
            "privacyStatus", "not returned"
        )
    )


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

    print("History Reborn Studio")
    print("Starting YouTube upload...")

    metadata = load_metadata()

    youtube = get_youtube()

    verify_channel(youtube)

    upload_video(
        youtube,
        video_path,
        metadata
    )


if __name__ == "__main__":
    try:
        main()

    except HttpError as error:
        print("YouTube API error:", error)
        sys.exit(1)

    except Exception as error:
        print("Upload failed:", error)
        sys.exit(1)
