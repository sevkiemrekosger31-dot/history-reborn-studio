
"""History Reborn Studio - Historical Shorts Video Engine."""

import base64
import json
import os
import subprocess
from pathlib import Path

from PIL import ImageFont
from openai import OpenAI

OUT = Path("output")
OUT.mkdir(exist_ok=True)

SOURCE = Path("approved/history_script.json")
FPS = 25

FONT = os.getenv(
    "CAPTION_FONT",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
)


def run(args):
    subprocess.run(args, check=True)


def duration(path):
    result = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path)
        ],
        text=True
    )
    return float(result.strip())


def load_approved():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))

    if data.get("human_fact_checked") is not True:
        raise ValueError("Historical approval is missing.")

    sources = data.get("verified_sources")

    if not isinstance(sources, list) or not sources:
        raise ValueError("Verified sources are required.")

    for source in sources:
        if isinstance(source, dict):
            if not source.get("title") or not source.get("url"):
                raise ValueError("Source title or URL missing.")
        elif not isinstance(source, str) or not source.strip():
            raise ValueError("Invalid historical source.")

    narration = data.get("narration")

    if not isinstance(narration, str) or not narration.strip():
        raise ValueError("Narration is missing.")

    prompts = data.get("visual_prompts")

    if not isinstance(prompts, list) or len(prompts) != 8:
        raise ValueError("Exactly 8 visual prompts required.")

    if not all(isinstance(p, str) and p.strip() for p in prompts):
        raise ValueError("Empty or invalid visual prompt.")

    return data


def format_sources(sources):
    lines = []

    for source in sources:
        if isinstance(source, dict):
            title = source.get("title", "Historical source")
            url = source.get("url", "")
            lines.append(f"{title}: {url}")
        else:
            lines.append(str(source))

    return "\n".join(lines)


def make_voice(client, narration):
    path = OUT / "voice.mp3"

    for speed in (1.0, 1.12, 0.92):
        print(f"Generating narration at speed {speed}")

        with client.audio.speech.with_streaming_response.create(
            model=os.getenv("TTS_MODEL", "tts-1"),
            voice="onyx",
            input=narration,
            speed=speed
        ) as response:
            response.stream_to_file(path)

        length = duration(path)

        print(f"Voice duration: {length:.1f} seconds")

        if 45 <= length <= 90:
            return length

    raise ValueError(
        "Narration must be 45-90 seconds. "
        "Please revise the script."
    )


def stamp(seconds):
    centiseconds = max(0, round(seconds * 100))

    hours, remainder = divmod(centiseconds, 360000)
    minutes, remainder = divmod(remainder, 6000)
    secs, centis = divmod(remainder, 100)

    return f"{hours}:{minutes:02}:{secs:02}.{centis:02}"


def escape_ass(text):
    return (
