
"""History Reborn Studio: approved script -> 8 AI stills, narration, captions, MP4."""

import base64
import json
import os
import subprocess
from pathlib import Path
from PIL import ImageFont
from openai import OpenAI, BadRequestError

OUT = Path('output')
OUT.mkdir(exist_ok=True)

SOURCE = Path(os.getenv(
    'HISTORY_SCRIPT_FILE',
    'approved/history_script.json'
))

FPS = 25

client = OpenAI(
    api_key=os.environ['OPENAI_API_KEY'],
    timeout=180,
    max_retries=2
)

IMAGE_MODEL = 'gpt-image-2.6-flare'

FONT = os.getenv(
    'CAPTION_FONT',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
)


def run(args):
    subprocess.run(args, check=True)


def duration(path):
    return float(subprocess.check_output([
        'ffprobe', '-v', 'error',
        '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1',
        str(path)
    ], text=True).strip())


def load_approved():
    print(f'Loading selected script: {SOURCE}', flush=True)

    data = json.loads(SOURCE.read_text(encoding='utf-8'))

    if os.getenv('AUTO_REVIEW_MODE') == '1':
        review = data.get('automated_validation', {})

        approved = (
            data.get('status') == 'AUTO_VERIFIED'
            and review.get('status') == 'AUTO_VERIFIED'
            and review.get('confidence') in ('high', 'medium')
            and review.get('issues') == []
        )

        print(f'Approval check: {approved}', flush=True)

        if not approved:
            raise ValueError(
                'Automated review did not approve this script.'
            )

    else:
        if data.get('human_fact_checked') is not True:
            raise ValueError('Human fact-check approval missing.')

        if (
            not isinstance(data.get('verified_sources'), list)
            or not data['verified_sources']
        ):
            raise ValueError('Verified sources required.')

    if (
        not isinstance(data.get('narration'), str)
        or not data['narration'].strip()
    ):
        raise ValueError('Missing narration')

    if (
        not isinstance(data.get('visual_prompts'), list)
        or len(data['visual_prompts']) != 8
        or not all(
            isinstance(x, str) and x.strip()
            for x in data['visual_prompts']
        )
    ):
        raise ValueError('Exactly 8 visual prompts required')

    return data


def make_voice(text):
    import requests

    path = OUT / 'voice.mp3'
    api_key = os.environ['FISH_AUDIO_API_KEY'].strip()
    voice_id = os.environ['FISH_AUDIO_VOICE_ID'].strip()
    if not api_key or not voice_id:
        raise ValueError('Fish Audio API key or voice ID missing.')

    model = os.getenv('FISH_AUDIO_MODEL', 's3-pro-free').strip()
    if model != 's3-pro-free':
        raise ValueError('Only the free Fish Audio model is enabled for this test.')
    print(f'Fish Audio model: {model}', flush=True)
    print('Generating narration with Fish Audio...', flush=True)
    response = requests.post(
        'https://api.fish.audio/v1/tts',
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'model': model,
        },
        json={
            'text': text,
            'reference_id': voice_id,
            'format': 'mp3',
            'mp3_bitrate': 128,
        },
        timeout=180,
    )
    if not response.ok:
        raise RuntimeError(f'Fish Audio HTTP {response.status_code}: {response.text[:500]}')
    response.raise_for_status()
    if not response.content:
        raise ValueError('Fish Audio returned empty audio.')
    path.write_bytes(response.content)
    length = duration(path)
    if length <= 0:
        raise ValueError('Invalid audio duration.')

    if not 45 <= length <= 90:
        target = max(46, min(89, length))
        ratio = length / target
        if not 0.5 <= ratio <= 2.0:
            raise ValueError('Fish Audio narration duration too far outside target.')
        adjusted = OUT / 'voice_adjusted.mp3'
        run([
            'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
            '-i', str(path), '-af', f'atempo={ratio:.8f}',
            '-b:a', '128k', str(adjusted),
        ])
        adjusted.replace(path)
        length = duration(path)

    if not 45 <= length <= 90:
        raise ValueError('Voiceover outside 45-90 seconds.')
    print(f'Fish Audio voice duration: {length:.1f}s', flush=True)
    return length


def stamp(t):
    centi = max(0, round(t * 100))
    h, rem = divmod(centi, 360000)
    m, rem = divmod(rem, 6000)
    s, c = divmod(rem, 100)

    return f'{h}:{m:02}:{s:02}.{c:02}'


def escape_ass(s):
    return (
        s.replace('\\', '')
        .replace('{', '')
        .replace('}', '')
        .replace('\n', ' ')
    )


def chunks_for_caption(words, font):
    chunks = []
    current = []
    max_width = 740

    for word in words:
        trial = ' '.join(current + [word])

        if font.getlength(trial) <= max_width and len(current) < 5:
            current.append(word)

        else:
            if current:
                chunks.append(current)

            if font.getlength(word) > max_width:
                raise ValueError(f'Caption word too wide: {word}')

            current = [word]

    if current:
        chunks.append(current)

    return chunks


def make_captions():
    print('Generating subtitles...', flush=True)

    with (OUT / 'voice.mp3').open('rb') as f:
        result = client.audio.transcriptions.create(
            model='whisper-1',
            file=f,
            response_format='verbose_json',
            timestamp_granularities=['segment']
        )

    segments = getattr(result, 'segments', None) or []

    if not segments:
        raise ValueError('No timed transcription segments')

    font = ImageFont.truetype(FONT, 57)

    header = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,57,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,1,2,155,185,405,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''

    lines = [header]

    for segment in segments:

        start = float(
            segment['start']
            if isinstance(segment, dict)
            else segment.start
        )

        end = float(
            segment['end']
            if isinstance(segment, dict)
            else segment.end
        )

        content = str(
            segment['text']
            if isinstance(segment, dict)
            else segment.text
        )

        words = content.split()

        if not words or end <= start:
            continue

        chunks = chunks_for_caption(words, font)
        offset = start

        for chunk in chunks:
            next_t = offset + (end - start) * len(chunk) / len(words)
            caption = escape_ass(' '.join(chunk))

            lines.append(
                f'Dialogue: 0,{stamp(offset)},{stamp(next_t)},'
                f'Default,,0,0,0,,{caption}\n'
            )

            offset = next_t

    (OUT / 'subtitles.ass').write_text(
        ''.join(lines),
        encoding='utf-8'
    )

    print('Subtitles completed.', flush=True)


def make_images(prompts):

    print(f'Using image model: {IMAGE_MODEL}', flush=True)

    for i, prompt in enumerate(prompts, 1):

        print(f'Generating historical scene {i}/8', flush=True)

        path = OUT / f'scene_{i:02}.png'

        p = (
            'Educational historical documentary reconstruction. '
            'Photorealistic cinematic photography. '
            'Historically accurate architecture, clothing and materials. '
            'Natural lighting and realistic atmosphere. '
            'Peaceful historical imagery only. '
            'Do not depict violence, combat, injuries, blood or gore. '
            'Use peaceful surroundings and historical architecture '
            'instead of any violent action described in the scene. '
            'No captions, logos, watermarks or text. '
            'Vertical portrait composition. '
            'Scene context: ' + prompt
        )

        try:
            result = client.images.generate(
                model=IMAGE_MODEL,
                prompt=p,
                size='1024x1536',
                quality='medium',
                n=1
            )

        except BadRequestError as exc:

            error_text = str(exc).lower()

            if not any(term in error_text for term in (
                'safety',
                'violence',
                'content_policy',
                'moderation'
            )):
                raise

            print(
                f'Scene {i}/8 rejected by safety system. '
                'Using a peaceful museum exhibit instead.',
                flush=True
            )

            safe_prompt = (
                'Photorealistic educational museum exhibit. '
                'A peaceful gallery displaying antique pottery, '
                'historical textiles, architectural models and '
                'everyday historical household objects. '
                'Warm cinematic museum lighting. '
                'Realistic materials and documentary photography. '
                'Empty gallery, peaceful atmosphere. '
                'No weapons or depictions of violence. '
                'No captions, logos or readable text. '
                'Vertical portrait composition.'
            )

            result = client.images.generate(
                model=IMAGE_MODEL,
                prompt=safe_prompt,
                size='1024x1536',
                quality='medium',
                n=1
            )

        encoded = result.data[0].b64_json

        if not encoded:
            raise ValueError(f'No image data for scene {i}')

        path.write_bytes(base64.b64decode(encoded))

        print(f'Scene {i}/8 completed', flush=True)


def render(length):

    print('Rendering video...', flush=True)

    each = length / 8

    for i in range(1, 9):

        run([
            'ffmpeg',
            '-hide_banner',
            '-loglevel', 'error',
            '-y',
            '-loop', '1',
            '-framerate', str(FPS),
            '-i', str(OUT / f'scene_{i:02}.png'),
            '-vf',
            'scale=1080:1920:force_original_aspect_ratio=increase,'
            'crop=1080:1920,setsar=1,fps=25',
            '-t', str(each),
            '-an',
            '-c:v', 'libx264',
            '-preset', 'veryfast',
            '-crf', '25',
            '-pix_fmt', 'yuv420p',
            str(OUT / f'clip_{i:02}.mp4')
        ])

    (OUT / 'clips.txt').write_text(
        ''.join(
            f"file 'clip_{i:02}.mp4'\n"
            for i in range(1, 9)
        ),
        encoding='utf-8'
    )

    run([
        'ffmpeg',
        '-hide_banner',
        '-loglevel', 'error',
        '-y',
        '-f', 'concat',
        '-safe', '0',
        '-i', str(OUT / 'clips.txt'),
        '-c', 'copy',
        str(OUT / 'joined.mp4')
    ])

    run([
        'ffmpeg',
        '-hide_banner',
        '-loglevel', 'error',
        '-y',
        '-i', str(OUT / 'joined.mp4'),
        '-i', str(OUT / 'voice.mp3'),
        '-vf', 'ass=output/subtitles.ass',
        '-map', '0:v:0',
        '-map', '1:a:0',
        '-c:v', 'libx264',
        '-preset', 'veryfast',
        '-crf', '25',
        '-pix_fmt', 'yuv420p',
        '-c:a', 'aac',
        '-b:a', '160k',
        '-t', str(length),
        '-movflags', '+faststart',
        str(OUT / 'history_short.mp4')
    ])

    final = OUT / 'history_short.mp4'

    if not final.exists() or final.stat().st_size == 0:
        raise RuntimeError('Output video missing')

    final_length = duration(final)

    if not 45 <= final_length <= 90:
        raise RuntimeError(
            f'Rendered video duration out of bounds: {final_length}'
        )

    print(
        f'VIDEO READY: {final} ({final_length:.1f}s)',
        flush=True
    )


def main():

    print('HISTORY REBORN STUDIO STARTED', flush=True)

    data = load_approved()

    description = (
        "Step into the past and discover the stories, mysteries, "
        "and moments that shaped our world. ⏳\n\n"
        "What would YOU have done if you were there? "
        "Tell us in the comments! 👇\n\n"
        "Love history brought to life? Subscribe to "
        "History Reborn Studio for more cinematic journeys "
        "through time! 🔔\n\n"
        "AI-generated historical reconstruction. "
        "Some scenes are dramatized for storytelling and "
        "are not documented eyewitness accounts.\n\n"
        "#History #HistoryReborn #HistoryShorts #Shorts"
    )

    metadata = {
        'title': str(data['title'])[:95],
        'description': description
    }

    (OUT / 'youtube_metadata.json').write_text(
        json.dumps(
            metadata,
            indent=2,
            ensure_ascii=False
        ),
        encoding='utf-8'
    )

    print('YouTube metadata created.', flush=True)

    length = make_voice(data['narration'])

    make_captions()

    make_images(data['visual_prompts'])

    render(length)

    if not (OUT / 'youtube_metadata.json').is_file():
        raise RuntimeError('YouTube metadata missing')

    if not (OUT / 'history_short.mp4').is_file():
        raise RuntimeError('Final video missing')

    print(
        'HISTORY REBORN VIDEO AND METADATA READY',
        flush=True
    )


if __name__ == '__main__':
    main()
