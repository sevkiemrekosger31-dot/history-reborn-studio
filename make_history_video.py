
"""History Reborn Studio: approved script -> 4 cinematic plates, narration, captions, MP4."""

from usage_history import record, budget_check
from editorial import BRAND, TAGS, describe, issues, spoken_text
from speech import align, srt, phrases, boundary
import retry_media
import base64
import json
import os
import subprocess
from pathlib import Path
from fish_retry import request_voice
from PIL import ImageFont
from openai import OpenAI, BadRequestError

OUT = Path('output')
OUT.mkdir(exist_ok=True)

SOURCE = Path(os.getenv(
    'HISTORY_SCRIPT_FILE',
    'approved/history_script.json'
))

FPS = 25

def openai_client():
    # Archival edits use the same voice, caption and audio tools without image credits.
    return OpenAI(api_key=os.environ['OPENAI_API_KEY'], timeout=180, max_retries=0)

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
            and data.get('auto_verification',{}).get('status') == 'AUTO_SOURCE_SUPPORTED'
            and bool(data.get('verified_sources'))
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


def paced_duration(words, length):
    """Keep a naturally delivered read intact. Nudge outliers before alignment."""
    if words < 1 or length <= 0:
        raise ValueError('Invalid narration duration or word count.')
    # Leave room for MP3 encoder padding at the existing 45–90 second limits.
    if not 45 <= length <= 90:
        return max(46, min(89, length))
    wpm = words * 60 / length
    if 155 <= wpm <= 172:
        return length
    ratio = min(1.06, max(.94, 163 / wpm))
    if wpm < 155:
        return min(length, max(46, length / ratio))
    return max(length, min(89, length / ratio))


def make_voice(text):

    path = OUT / 'voice.mp3'
    api_key = os.environ['FISH_AUDIO_API_KEY'].strip()
    voice_id = os.environ['FISH_AUDIO_VOICE_ID'].strip()
    if not api_key or not voice_id:
        raise ValueError('Fish Audio API key or voice ID missing.')

    model = os.getenv('FISH_AUDIO_MODEL', 's3-pro-free').strip()
    if model != 's3-pro-free':
        raise ValueError('Only the free Fish Audio model is enabled for this test.')
    key = (model,voice_id,direct(text),'mp3-128')
    if retry_media.restore(path,key):
        length = duration(path)
        if 45<=length<=90:
            return length
    budget_check("voice")
    print(f'Fish Audio model: {model}', flush=True)
    print('Generating narration with Fish Audio...', flush=True)
    response = request_voice(
        'https://api.fish.audio/v1/tts',
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'model': model,
        },
        json={
            'text': direct(text),
            'reference_id': voice_id,
            'format': 'mp3',
            'mp3_bitrate': 128,
        },
        timeout=180,
    )
    if not response.content:
        raise ValueError('Fish Audio returned empty audio.')
    record('Fish Audio',model)
    path.write_bytes(response.content)
    length = duration(path)
    if length <= 0:
        raise ValueError('Invalid audio duration.')

    target = paced_duration(len(text.split()), length)
    if abs(target-length) > .01:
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
    retry_media.save(path,key)
    print(f'Fish Audio voice duration: {length:.1f}s, {60*len(text.split())/length:.0f} words/min', flush=True)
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


def preflight():
    # Read only, do not spend on script generation for an expired credential.
    import requests
    if not os.environ.get('OPENAI_API_KEY','').strip():
        raise RuntimeError('Missing OPENAI_API_KEY')
    response = requests.get('https://api.openai.com/v1/models',
        headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'].strip()},timeout=25)
    if response.status_code == 401:
        raise RuntimeError('OpenAI rejected OPENAI_API_KEY. Update the repository secret before retrying.')
    if response.status_code == 403:
        # A restricted key may generate images without models.list permission.
        print('::warning::Model listing restricted. Unable to verify generation permissions.')
        return
    response.raise_for_status()
    print('OpenAI authentication check passed. Billing and generation quotas are separate.')

def paragraphs(text):
    import re
    parts=[s.strip() for s in text.splitlines() if s.strip()]
    if len(parts)==4 and min(len(s.split()) for s in parts)>=15:
        return parts
    sentences=re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])',text.strip())
    if len(sentences)<4:
        return [text.strip()]
    ends=[0]
    for i in range(1,4):
        target=len(text)*i/4
        ends.append(min(range(ends[-1]+1,len(sentences)-3+i),
                        key=lambda j:abs(len(' '.join(sentences[:j]))-target)))
    ends.append(len(sentences))
    return [' '.join(sentences[a:b]) for a,b in zip(ends,ends[1:])]

def direct(text):
    return spoken_text(text.strip())

def letter_graphics(text, timed):
    """Show the two verified Hangul forms without relying on a generated glyph or CJK font."""
    if not text or len(text.split()) != len(timed):
        return []
    parts = paragraphs(text)
    if len(parts)!=4 or not parts[0].startswith('Press your lips together and hum.') or 'Hangul' not in parts[2]:
        return []
    # Use actual words as cues. A rewrite that no longer mentions the sign must not inherit it.
    signals = [(0,'That little square','M'), (2,'The square was','M'),
               (3,'The Korean letter for the N sound','N')]
    result = []
    for idx, phrase, letter in signals:
        fragment = parts[idx]
        if phrase not in fragment or (idx==0 and 'M sound' not in fragment):
            continue
        offset = sum(len(p.split()) for p in parts[:idx])
        start = timed[offset+len(fragment.split(phrase,1)[0].split())][0]
        end = min(start+4.4,timed[offset+len(fragment.split())-1][1])
        if end-start<1:
            continue
        # Separate from subtitles, in the quiet area below the speaker's face.
        def event(level, delay, style, body):
            return (f'Dialogue: {level},{stamp(start+delay)},{stamp(end)},Default,,0,0,0,,'
                    r'{\an7\pos(0,0)\bord0\shad0\fad(85,160)\p1' + style + '}' + body + '\n')
        result.append(event(2,0,r'\1c&H20190F&\1a&H28&','m 357 956 l 683 956 683 1282 357 1282'))
        paths = ['m 435 1034 l 457 1034 457 1204 435 1204',
                 'm 435 1182 l 605 1182 605 1204 435 1204']
        if letter=='M':
            paths[1:1] = ['m 435 1034 l 605 1034 605 1056 435 1056',
                          'm 583 1034 l 605 1034 605 1204 583 1204']
        for j, path in enumerate(paths):
            result.append(event(3,.08*j,r'\1c&H9FE5FF&',path))
    return result


def captions(timed, length, labels=None, text=None):
    font=ImageFont.truetype(FONT,57)
    header='''[Script Info]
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
    lines=[header]
    # A small dissolving location/date line stays above the subtitle safe area.
    if labels and text:
        seen=set()
        for scene,j,start,stop in timeline(text,timed,length):
            if scene in seen or scene>len(labels):
                continue
            seen.add(scene)
            label=escape_ass(labels[scene-1].upper())
            if not label or font.getlength(label)*.65>845:
                continue
            style=r'{\an8\pos(515,235)\fs36\fsp2\bord2.5\shad1\1c&H9FE5FF&\fad(140,310)}'
            lines.append(f'Dialogue: 1,{stamp(start/FPS+.08)},{stamp(start/FPS+2.8)},Default,,0,0,0,,{style}{label}\n')
    lines.extend(letter_graphics(text,timed))
    for chunk in phrases(timed, lambda s: font.getlength(s)<=730, 4, 2.1):
        for j,(start,end,_) in enumerate(chunk):
            stop=chunk[j+1][0] if j+1<len(chunk) else end
            if stop-start<.01:
                continue
            label=' '.join((r'{\1c&H59D4FF&}' + escape_ass(w) + r'{\1c&HFFFFFF&}')
                           if k==j else escape_ass(w) for k,(_,_,w) in enumerate(chunk))
            lines.append(f'Dialogue: 0,{stamp(start)},{stamp(stop)},Default,,0,0,0,,{label}\n')
    if len(lines)<2:
        raise ValueError('Empty subtitles')
    (OUT/'subtitles.ass').write_text(''.join(lines),encoding='utf-8')

def make_captions(length,text,labels=None):
    import hashlib
    audio = OUT/'voice.mp3'
    path = OUT/'word_times.json'
    key = ('whisper-1','en',hashlib.sha256(audio.read_bytes()).hexdigest())
    if retry_media.restore(path,key):
        timed = json.loads(path.read_text())
    else:
        budget_check("whisper")
        client = openai_client()
        with audio.open('rb') as f:
            transcript=client.audio.transcriptions.create(model='whisper-1',file=f,
                language='en',response_format='verbose_json',timestamp_granularities=['word'])
        record('OpenAI','whisper-1',seconds=length)
        timed=[]
        for w in transcript.words or []:
            row=w if isinstance(w,dict) else vars(w)
            start=max(0,float(row['start']))
            end=min(length,float(row['end']))
            label=str(row['word']).strip()
            if label and end>start:
                timed.append((start,end,label))
        path.write_text(json.dumps(timed))
    aligned, report = align(text,timed,length)
    retry_media.save(path,key)
    (OUT/'speech_check.json').write_text(json.dumps(report,indent=2))
    print(f"Spoken word alignment {report['match']:.1%}")
    if report['check_spelling']:
        print("::warning::Possible proper-name differences. See speech_check.json")
    captions(aligned,length,labels,text)
    (OUT/'captions.en.srt').write_text(srt(aligned),encoding='utf-8')
    return aligned

def make_images(prompts):
    client = openai_client()

    print(f'Using image model: {IMAGE_MODEL}', flush=True)

    if len(prompts)!=8:
        raise ValueError("Expected four pairs of scene descriptions")
    for i in range(1,5):
        wide,detail=prompts[2*i-2:2*i]
        prompt=(f"{wide} Foreground detail if consistent: {detail}. "
                "One photograph, no collage. Show the action in progress. Keep faces, hands "
                "and key object in the central half, above midline. Leave headroom and a quiet lower third.")

        print(f'Generating historical scene {i}/4', flush=True)

        path = OUT / f'scene_{i:02}.png'

        p = (
            'Educational historical reconstruction, photorealistic, natural light. '
            'Period-accurate clothing, buildings and materials. '
            'Peaceful imagery only. No violence, combat, injuries, blood or gore. '
            'Replace violent actions with peaceful surroundings or period architecture. '
            'Vertical 9:16. No captions, logos, watermarks or text. '
            'Scene context: ' + prompt
        )

        key = (IMAGE_MODEL,p,'1024x1536','medium')
        if retry_media.restore(path,key):
            continue
        budget_check('image',5-i)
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
                f'Scene {i}/4 rejected by safety system. '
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

            budget_check('image',5-i)
            result = client.images.generate(
                model=IMAGE_MODEL,
                prompt=safe_prompt,
                size='1024x1536',
                quality='medium',
                n=1
            )

        usage=getattr(result,'usage',None)
        record('OpenAI',IMAGE_MODEL,usage)
        if usage:
            print('Image usage:',usage,flush=True)
        encoded = result.data[0].b64_json

        if not encoded:
            raise ValueError(f'No image data for scene {i}')

        path.write_bytes(base64.b64decode(encoded))
        from PIL import Image
        with Image.open(path) as plate:
            plate.verify()
        retry_media.save(path,key)

        print(f'Scene {i}/4 completed', flush=True)


def timeline(text,timed,length):
    # Align the four scene changes to the spoken paragraph boundaries.
    parts=paragraphs(text)
    weights=[len(x.split()) for x in parts] if len(parts)==4 else [1]*4
    frames=round(length*FPS)
    edges=[0]
    for i in range(1,4):
        pos=round(len(timed)*sum(weights[:i])/sum(weights))
        goal=timed[min(pos,len(timed)-1)][0]
        if len(parts)==4 and len(timed)==sum(weights):
            edges.append(round(FPS*goal))
        else:
            edges.append(round(FPS*max((i-.22)*length/4,min((i+.22)*length/4,goal))))
    edges.append(frames)
    shots=[]
    for i,(lo,hi) in enumerate(zip(edges,edges[1:])):
        if hi-lo < FPS:
            raise ValueError('Scene too short')
        count=max(1,min(5,round((hi-lo)/(FPS*3.3))))
        prev=lo
        for j in range(count):
            target=lo+round((hi-lo)*(j+1)/count)
            if j+1==count:
                stop=hi
            else:
                # Prefer the start of a clause over an arbitrary mid-sentence cut.
                candidates = [(round(t*FPS),idx) for idx,(t,_,_) in enumerate(timed)
                              if abs(t*FPS-target)<FPS*.68 and t*FPS>prev+FPS]
                def rank(row):
                    frame,idx=row
                    clause=idx and timed[idx-1][2].rstrip('”"').endswith(('.',',','?','!'))
                    return abs(frame-target)-(FPS*.56 if clause else 0)
                stop=min(candidates,key=rank)[0] if candidates else target
                # Reveal the detail as the second sentence begins. Leave enough
                # frames for subsequent shots even on a very short paragraph.
                if j==0:
                    reveal = next((round(t*FPS) for idx,(t,_,_) in enumerate(timed)
                                   if idx and lo < round(t*FPS) < hi and boundary(timed[idx-1][2])), None)
                    if reveal and lo+FPS*1.5 <= reveal <= min(lo+FPS*4, target+FPS*.75, hi-(count-1)*FPS):
                        stop = reveal
                stop = max(prev+FPS, min(stop, hi-(count-j-1)*FPS))
            shots.append((i+1,j,prev,stop))
            prev=stop
    return shots

def score(text,shots,length):
    import numpy as np
    import wave
    import hashlib
    import re
    rate=24000
    seed=int.from_bytes(hashlib.sha256(text.encode()).digest()[:4],'big')
    rng=np.random.default_rng(seed)
    grid=np.arange(round(rate*length))/rate
    root=98*2**((seed%6)/12)
    sea=bool(re.search(r'\b(ocean|ship|harbor|sea|waves|river|coast|canal)\b',text,re.I))
    # Filtered wind, with a second rolling layer in maritime stories.
    def wind(period):
        return np.interp(grid,np.arange(0,length+1,period),rng.normal(size=len(np.arange(0,length+1,period))))
    mix=.006*wind(.003)*(.62+.35*np.sin(grid*1.34))
    if sea:
        mix+=.009*wind(.0008)*(.5+.45*np.sin(.78*grid))
    def tone(start,duration,hz,amp,attack):
        ix=round(start*rate)
        t=grid[ix:ix+round(duration*rate)]-start
        envelope=np.clip(t/attack,0,1)*np.exp(-4*t/duration)*np.clip((duration-t)*6,0,1)
        mix[ix:ix+len(t)]+=amp*envelope*(np.sin(6.283185*hz*t)+.19*np.sin(12.58*hz*t))
    for scene,j,a,b in shots:
        t=a/FPS
        chord=((0,7,15),(3,10,14),(-2,5,12),(0,7,14))[scene-1]
        if j==0:
            for semitone in chord:
                tone(t,14,root*2**(semitone/12),.012,.65)
            tone(t,.85,55,.035,.025)
        if j!=2:
            tone(t+.12,4,2*root*2**(chord[j%3]/12),.013,.015)
        if scene==3:
            tone(t+.5,.45,66,.018,.04)
    mix*=np.clip(grid*3,0,1)*np.clip((length-grid)/1.6,0,1)
    with wave.open(str(OUT/'score.wav'),'wb') as f:
        f.setparams((1,2,rate,0,'NONE','not compressed'))
        f.writeframes((np.clip(mix,-.7,.7)*32767).astype('<i2').tobytes())

def framing(scene, j, final=False):
    # Coordinates are fractions of the *cropped margin*. Keep the upper edge
    # almost fixed to avoid slicing off a face while moving into a detail.
    moves=[(1.00,1.05,.50,.08,.51,.10),(1.19,1.26,.30,.10,.49,.12),
           (1.27,1.15,.67,.13,.55,.09),(1.08,1.00,.58,.10,.50,.08),
           (1.16,1.24,.45,.10,.56,.12)]
    z,z2,x,y,x2,y2=moves[j]
    if final:
        return 1.15,1.0,.5,.10,.5,.08
    if scene==3 and j==0:
        z,z2=1.16,1.00
    if scene%2==0:
        x,x2=1-x,1-x2
    return z,z2,x,y,x2,y2


def render(length,text,timed):
    shots=timeline(text,timed,length)
    score(text,shots,length)
    (OUT/'shots.json').write_text(json.dumps(shots))
    # Scale before zoompan to reduce pixel stepping. Each cut has its own framing.
    clips=[]
    for index,(scene,j,start,stop) in enumerate(shots):
        count=stop-start
        z,z2,x,y,x2,y2=framing(scene,j,index==len(shots)-1)
        u=f'(0.5-0.5*cos(PI*on/{max(1,count-1)}))'
        vf=('scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,setsar=1,'
            f"zoompan=z='{z}+({z2-z})*{u}':x='(iw-iw/zoom)*({x}+({x2-x})*{u})':"
            f"y='(ih-ih/zoom)*({y}+({y2-y})*{u})':d={count}:s=1080x1920:fps={FPS},format=yuv420p")
        name=f'cut_{index:02}.mp4'
        run(['ffmpeg','-v','error','-y','-filter_threads','2','-i',str(OUT/f'scene_{scene:02}.png'),
             '-vf',vf,'-frames:v',str(count),'-c:v','libx264','-threads','3','-crf','17','-preset','veryfast',str(OUT/name)])
        clips.append(f"file '{name}'")
    (OUT/'clips.txt').write_text('\n'.join(clips)+'\n')
    final=OUT/'history_short.mp4'
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(OUT/'clips.txt'),
         '-i',str(OUT/'voice.mp3'),'-i',str(OUT/'score.wav'),
         '-filter_complex','[1:a]loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[v];'
         '[2:a]aresample=48000[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.93[a]',
         '-vf','ass=output/subtitles.ass','-map','0:v:0','-map','[a]','-c:v','libx264',
         '-threads','3','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',
         '-c:a','aac','-ar','48000','-b:a','160k','-t',str(length),'-movflags','+faststart',str(final)])
    video,audio=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams',
        '-of','json',str(final)]))['streams']
    if ((video['width'],video['height'],video['codec_name'],audio['codec_name'])!=(1080,1920,'h264','aac')
        or abs(float(video['duration'])-float(audio['duration']))>.15
        or not 45<=duration(final)<=90 or abs(duration(final)-length)>.15):
        raise RuntimeError('Final master failed validation')
    print('Validated',len(shots),'cuts across 4 plates',duration(final))

def main():

    print('HISTORY REBORN STUDIO STARTED', flush=True)

    data = load_approved()

    if os.getenv('AUTO_REVIEW_MODE') == '1':
        problems = issues(data,reviewed=True)
        if problems:
            raise ValueError(problems)
    description = describe(data)

    metadata = {
        'title': str(data['title'])[:95],
        'description': description, 'tags': TAGS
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

    location = '  /  '.join(filter(None,[data.get('historical_location'),data.get('historical_period')]))
    timed = make_captions(length, data['narration'], data.get('scene_labels') or [location])

    make_images(data['visual_prompts'])

    render(length,data['narration'],timed)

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

