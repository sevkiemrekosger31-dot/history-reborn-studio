
import os
import json
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def get_youtube():
    required = [
        "YOUTUBE_CLIENT_ID",
        "YOUTUBE_CLIENT_SECRET",
        "YOUTUBE_REFRESH_TOKEN",
    ]

    missing = [name for name in required if not os.getenv(name)]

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

    return build(
        "youtube",
        "v3",
        credentials=credentials,
        cache_discovery=False,
    )


def load_metadata():
    metadata_path = Path(
        os.getenv("VIDEO_METADATA", "output/metadata.json")
    )

    if not metadata_path.is_file():
        print("Metadata file not found. Using defaults.")
        return {}

    data = json.loads(
        metadata_path.read_text(encoding="utf-8")
    )

    if not isinstance(data, dict):
        raise ValueError("Metadata must be a JSON object")

    return data


def main():
    video_path = Path(
        os.getenv("VIDEO_FILE", "output/history_short.mp4")
    )

    if not video_path.is_file():
        raise FileNotFoundError(
            f"Video not found: {video_path}"
        )

    metadata = load_metadata()

    youtube = get_youtube()

    channel_response = youtube.channels().list(
        part="snippet",
        mine=True
    ).execute()

    channels = channel_response.get("items", [])

    if not channels:
        raise RuntimeError(
            "No YouTube channel found for this authorization"
        )

    channel = channels[0]
    channel_id = channel["id"]
    channel_name = channel["snippet"]["title"]

    print("Authorized YouTube channel:", channel_name)
    print("Channel ID:", channel_id)

    expected_channel = os.getenv(
        "YOUTUBE_CHANNEL_ID", ""
    ).strip()

    if not expected_channel:
        raise RuntimeError(
            "YOUTUBE_CHANNEL_ID is required. "
            "Set it to the History Reborn Studio channel ID."
        )

    if channel_id != expected_channel:
        raise RuntimeError(
            "Wrong YouTube channel! Upload cancelled."
        )

    title = str(
        metadata.get("title", "History Reborn Studio #Shorts")
    )[:100]

    description = str(
        metadata.get(
            "description",
            "Historical reconstruction with AI-generated visuals.\n"
            "#History #HistoryReborn #Shorts"
        )
    )[:5000]

    tags = metadata.get(
        "tags",
        ["History", "HistoryReborn", "Shorts"]
    )

    if not isinstance(tags, list):
        tags = ["History", "HistoryReborn", "Shorts"]

    # Keep uploads private until the channel is verified.
    privacy = "private"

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

    print("Starting private YouTube upload...")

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
                f"Upload progress: {int(progress.progress() * 100)}%"
            )

    video_id = response["id"]

    print("UPLOAD SUCCESSFUL")
    print("Video ID:", video_id)
    print("URL:", f"https://youtu.be/{video_id}")
    print("Privacy:", privacy)


if __name__ == "__main__":
    try:
        main()
    except HttpError as error:
        print("YouTube API error:", error)
        sys.exit(1)
    except Exception as error:
        print("Upload failed:", error)
        sys.exit(1)
