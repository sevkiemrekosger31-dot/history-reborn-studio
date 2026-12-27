"""Optional after-delivery step. Can set a thumbnail, never insert or edit a video."""
import os
from pathlib import Path
import re
import subprocess
import time

RENDERER = Path(__file__).with_name("short_cover.cjs")


def render(profile, movie, title, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.unlink(missing_ok=True)
    ready = Path(movie).with_name("cover.jpg")
    if ready.is_file():                                  # drawn together with the video: use it as it is
        if not 4 <= ready.stat().st_size < 2_000_000 or ready.read_bytes()[:3] != b'\xff\xd8\xff':
            raise ValueError("Unexpected cover payload")
        dest.write_bytes(ready.read_bytes())
        return
    # The local renderer needs only the executable search path, never provider keys.
    subprocess.run(["node", str(RENDERER), profile, str(Path(movie).resolve()), title, str(dest)],
                   env={"PATH": os.environ["PATH"], "LANG": "C.UTF-8"},
                   timeout=50, check=True, capture_output=True)
    if not 4 <= dest.stat().st_size < 10_000_000 or dest.read_bytes()[:3] != b'\xff\xd8\xff':
        raise ValueError("Unexpected cover payload")


def processing_reader(credentials):
    """For upload-only clients, use read-only access only if already granted."""
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    reader = Credentials(token=None, refresh_token=credentials.refresh_token,
                         client_id=credentials.client_id, client_secret=credentials.client_secret,
                         token_uri=credentials.token_uri,
                         scopes=["https://www.googleapis.com/auth/youtube.readonly"])
    reader.refresh(Request())
    return build("youtube", "v3", credentials=reader, cache_discovery=False)


def wait_for_processing(reader, video_id):
    for pause in (0, 4, 8, 12, 18, 24):
        if pause:
            time.sleep(pause)
        response = reader.videos().list(
            part="processingDetails", id=video_id,
            fields="items(id,processingDetails(processingStatus))").execute(num_retries=0)
        rows = response.get("items", [])
        if not rows:
            continue
        if len(rows) != 1 or rows[0].get("id") != video_id:
            return "id_mismatch"
        status = rows[0].get("processingDetails", {}).get("processingStatus")
        if status == "succeeded":
            return "ready"
        if status and status != "processing":
            return "processing_failed"
    return "processing_timeout"


def attach(service, profile, video_id, movie, title, *, upload_credentials=None):
    """Never propagate thumbnail or reporting errors to the publication ledger."""
    stage = "render"
    try:
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
            raise ValueError("Unexpected YouTube ID")
        dest = Path("cover-output") / (video_id + ".jpg")
        render(profile, movie, title, dest)
        stage = "processing_check"
        # Isolate read access from the uploader so a missing grant cannot block delivery.
        reader = service
        if upload_credentials is not None:
            scopes = upload_credentials.granted_scopes or upload_credentials.scopes or []
            if not any(s.rsplit("/", 1)[-1] in ("youtube", "youtube.readonly", "youtube.force-ssl")
                       for s in scopes):
                stage = "read_access"
                reader = processing_reader(upload_credentials)
                stage = "processing_check"
        status = wait_for_processing(reader, video_id)
        if status == "ready":
            stage = "thumbnail_set"
            from googleapiclient.http import MediaFileUpload
            result = service.thumbnails().set(
                videoId=video_id, media_body=MediaFileUpload(str(dest), mimetype="image/jpeg",
                                                           resumable=False)).execute(num_retries=0)
            status = "accepted" if result.get("items") else "unconfirmed"
    except Exception as exc:
        http_code = getattr(getattr(exc, "resp", None), "status", None)
        status = stage + "_" + (str(http_code) if isinstance(http_code, int) else type(exc).__name__)
    try:
        line = f"Shorts cover · {profile} · {video_id} · {status}"
        if status == "accepted" and dest.is_file():
            (dest.parent / 'accepted').touch()
        if status != "accepted":
            line += " · Check the existing video in Studio. Do not upload it again."
        print(("" if status == "accepted" else "::warning::") + line, flush=True)
        if os.getenv("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as out:
                print("\n" + line, file=out)
    except OSError:
        pass
    return status
