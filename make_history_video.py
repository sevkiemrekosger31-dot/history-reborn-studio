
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
        text.replace("\\", "")
        .replace("{", "")
        .replace("}", "")
        .replace("\n", " ")
    )


def caption_chunks(words, font):
    chunks = []
    current = []

    max_width = 740

    for word in words:
        trial = " ".join(current + [word])

        if font.getlength(trial) <= max_width and len(current) < 5:
            current.append(word)
        else:
            if current:
                chunks.append(current)

            if font.getlength(word) > max_width:
                raise ValueError(
                    f"Caption word exceeds safe width: {word}"
                )

            current = [word]

    if current:
        chunks.append(current)

    return chunks


def make_captions(client):
    print("Generating synchronized subtitles...")

    with (OUT / "voice.mp3").open("rb") as audio:
        result = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio,
            response_format="verbose_json",
            timestamp_granularities=["segment"]
        )

    segments = getattr(result, "segments", None) or []

    if not segments:
        raise ValueError("No subtitle timestamps returned.")

    font = ImageFont.truetype(FONT, 57)

    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,57,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,2,155,185,405,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    lines = [header]

    for segment in segments:
        if isinstance(segment, dict):
            start = float(segment["start"])
            end = float(segment["end"])
            content = str(segment["text"])
        else:
            start = float(segment.start)
            end = float(segment.end)
            content = str(segment.text)

        words = content.split()

        if not words or end <= start:
            continue

        chunks = caption_chunks(words, font)
        offset = start

        for chunk in chunks:
            next_time = offset + (
                (end - start) * len(chunk) / len(words)
            )

            caption = escape_ass(" ".join(chunk))

            lines.append(
                f"Dialogue: 0,{stamp(offset)},"
                f"{stamp(next_time)},Default,,0,0,0,,"
                f"{caption}\n"
            )

            offset = next_time

    (OUT / "subtitles.ass").write_text(
        "".join(lines),
        encoding="utf-8"
    )

    print("Subtitles created.")


def make_images(client, prompts):
    for index, prompt in enumerate(prompts, start=1):
        print(
            f"Generating historical scene {index}/8",
            flush=True
        )

        full_prompt = (
            "Historically grounded documentary reconstruction. "
            "Photorealistic natural camera appearance. "
            "Authentic historical clothing, buildings and tools. "
            "Realistic lighting and ordinary human expressions. "
            "No modern objects, fantasy, logos, captions, "
            "watermarks or added text. "
            "Vertical 9:16 portrait composition. "
            "Scene: " + prompt
        )

        result = client.images.generate(
            model=os.getenv(
                "IMAGE_MODEL",
                "gpt-image-1-mini"
            ),
            prompt=full_prompt,
            size="1024x1536",
            quality="medium",
            n=1
        )

        encoded = result.data[0].b64_json

        if not encoded:
            raise ValueError(
                f"No image returned for scene {index}"
            )

        image_path = OUT / f"scene_{index:02}.png"

        image_path.write_bytes(
            base64.b64decode(encoded)
        )

    print("All 8 historical scenes generated.")


def render_video(length):
    print("Starting video montage...")

    scene_length = length / 8

    for index in range(1, 9):
        image_path = OUT / f"scene_{index:02}.png"
        clip_path = OUT / f"clip_{index:02}.mp4"

        run([
            "ffmpeg",
            "-hide_banner",
            "-loglevel", "error",
            "-y",
            "-loop", "1",
            "-framerate", str(FPS),
            "-i", str(image_path),
            "-vf",
            "scale=1080:1920:"
            "force_original_aspect_ratio=increase,"
            "crop=1080:1920,setsar=1,fps=25",
            "-t", str(scene_length),
            "-an",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "25",
            "-pix_fmt", "yuv420p",
            str(clip_path)
        ])

    clips_file = OUT / "clips.txt"

    clips_file.write_text(
        "".join(
            f"file 'clip_{index:02}.mp4'\n"
            for index in range(1, 9)
        ),
        encoding="utf-8"
    )

    joined = OUT / "joined.mp4"

    run([
        "ffmpeg",
        "-hide_banner",
        "-loglevel", "error",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(clips_file),
        "-c", "copy",
        str(joined)
    ])

    final_video = OUT / "history_short.mp4"

    run([
        "ffmpeg",
        "-hide_banner",
        "-loglevel", "error",
        "-y",
        "-i", str(joined),
        "-i", str(OUT / "voice.mp3"),
        "-vf", "ass=output/subtitles.ass",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "25",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "160k",
        "-t", str(length),
        "-movflags", "+faststart",
        str(final_video)
    ])

    if not final_video.exists():
        raise RuntimeError("Final MP4 was not created.")

    if final_video.stat().st_size == 0:
        raise RuntimeError("Final MP4 is empty.")

    final_length = duration(final_video)

    if not 45 <= final_length <= 90:
        raise RuntimeError(
            f"Invalid final video duration: {final_length}"
        )

    print(
        f"VIDEO READY: {final_video} "
        f"({final_length:.1f} seconds)",
        flush=True
    )


def main():
    print("HISTORY REBORN STUDIO")
    print("Loading approved historical script...")

    # Validate the script before making API requests.
    data = load_approved()

    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is missing.")

    client = OpenAI(
        api_key=os.environ["OPENAI_API_KEY"]
    )

    source_text = format_sources(
        data["verified_sources"]
    )

    description = (
        "Historical reconstruction with dramatized "
        "everyday-life details. AI-generated visuals.\n\n"
        "Sources:\n"
        + source_text
        + "\n\n#History #HistoryReborn #Shorts"
    )

    metadata = {
        "title": data["title"][:95],
        "description": description
    }

    (OUT / "youtube_metadata.json").write_text(
        json.dumps(
            metadata,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Metadata created successfully.")

    length = make_voice(
        client,
        data["narration"]
    )

    make_captions(client)

    make_images(
        client,
        data["visual_prompts"]
    )

    render_video(length)

    print("HISTORY REBORN VIDEO COMPLETED")


if __name__ == "__main__":
    main()
