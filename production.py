"""Run-local state, text gates, and a final media check before public delivery."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from editorial import BRAND, PROMPT_VERSION, TEMPLATE, TAGS, describe, issues, validate_file
import retry_media as cache
from usage_history import FILE, estimated_total, can_finish

OUT = Path('output')
SCRIPT = OUT/'selected.json'

def write(path,data):
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def approved(data):
    review = data.get('automated_validation',{})
    evidence = data.get('auto_verification',{})
    if (data.get('status')!='AUTO_VERIFIED' or review.get('status')!='AUTO_VERIFIED'
            or review.get('confidence') not in ('high','medium') or review.get('issues')!=[]
            or evidence.get('status')!='AUTO_SOURCE_SUPPORTED' or evidence.get('issues')!=[]
            or data.get('prompt_version')!=PROMPT_VERSION):
        raise ValueError('Story did not clear both reviews')
    problems=issues(data,reviewed=True)
    if problems:
        raise ValueError(problems)

def call(*args):
    return subprocess.run([sys.executable,*map(str,args)]).returncode

def worth_revising(data, index):
    # A long first rejection is a poor bet. Warnings never count as blockers.
    blockers = (data.get('editorial_issues', []) +
                data.get('automated_validation', {}).get('issues', []) +
                data.get('auto_verification', {}).get('issues', []))
    if index == 1 and len(set(blockers)) >= 3:
        from generate_history import load_history, unused_reserves
        if unused_reserves(load_history()):
            print('Several blocking issues. Switching to a fresh local draft.')
            return False
        # With no reserve, spend on the specific feedback before paying for
        # another search and draft. Both reviews still have to pass again.
        print('No local draft left. Checking the budget for a targeted revision.')
    if not data.get('source_evidence'):
        return can_finish('revision')
    from revise_history import can_revise
    return can_revise(data)

class RepeatedStory(ValueError):
    """Select the existing reserve path without commissioning another review."""


def check_original(data, records=Path("records")):
    """Use local delivery receipts before voice, art or a YouTube API request."""
    def words(value):
        return re.findall(r"[^\W_]+", (value or "").casefold())
    title = words(data["title"][:95])
    narration = data["narration"]
    lead = words(narration)[:15]
    digest = cache.digest(narration)
    for path in records.glob("*.json"):
        row = json.loads(path.read_text(encoding="utf-8"))
        if digest == row.get("script_hash") or title == words((row.get("title") or "")[:95]):
            raise RepeatedStory("Previously delivered script or title")
        if len(lead) == 15 and lead == words(row.get("opening"))[:15]:
            raise RepeatedStory("Repeated opening passage")


def prepare(require_prior_usage=False):
    OUT.mkdir(exist_ok=True)
    os.environ['SCRIPTS_PER_RUN']='1'
    run = os.getenv('GITHUB_RUN_ID','local')
    if cache.restore(FILE,run):
        print('Restored previous estimated charges for this run')
        if require_prior_usage and any(r.get('estimated_usd') is None for r in json.loads(FILE.read_text())):
            raise RuntimeError('Unpriced prior usage. Stop before spending again.')
    elif require_prior_usage:
        raise RuntimeError('Missing prior usage. Stop before spending again.')
    SCRIPT.unlink(missing_ok=True)
    if not cache.restore(SCRIPT,[run,PROMPT_VERSION,TEMPLATE]):
        for index in (1,2):
            os.environ['HISTORY_INDEX']=str(index)
            if not can_finish('history'):
                break
            rc = call('generate_history.py')
            if rc == 2:
                # No viable draft. Never read a previous candidate's path.
                continue
            if rc:
                raise RuntimeError('Could not generate a candidate')
            path = Path((OUT/'candidate_path.txt').read_text().strip())
            for attempt in (1,2):
                if validate_file(path):
                    try:
                        check_original(json.loads(path.read_text()))
                    except RepeatedStory as error:
                        print(error)
                        break
                    if call('verify_history.py',path):
                        raise RuntimeError('Historical review incomplete')
                    if json.loads(path.read_text())['automated_validation']['status']=='AUTO_VERIFIED':
                        rc=call('source_review.py',path)
                        if rc==0:
                            approved(json.loads(path.read_text()))
                            SCRIPT.write_bytes(path.read_bytes())
                            break
                        if rc!=2:
                            raise RuntimeError('Source review incomplete')
                if attempt == 1:
                    if not worth_revising(json.loads(path.read_text()), index):
                        break
                    if call('revise_history.py',path):
                        break
            if SCRIPT.exists():
                break
        if not SCRIPT.exists():
            raise RuntimeError('No fully reviewed story within budget. Publishing stopped.')
        cache.save(SCRIPT,[run,PROMPT_VERSION,TEMPLATE])
    data=json.loads(SCRIPT.read_text())
    approved(data)
    check_original(data)
    write(OUT/'metadata.json',dict(title=data['title'][:95],description=describe(data),tags=TAGS))
    print('Script and sources approved. Ready for duplicate check.')

def quality():
    from make_history_video import duration
    data=json.loads(SCRIPT.read_text())
    approved(data)
    metadata=json.loads((OUT/'metadata.json').read_text())
    if (metadata != json.loads((OUT/'youtube_metadata.json').read_text())
            or metadata['title']!=data['title'][:95] or metadata['description']!=describe(data)
            or BRAND not in metadata['description'] or '**' in metadata['description']):
        raise ValueError('Metadata drift')
    movie=OUT/'history_short.mp4'
    length=duration(movie)
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(movie)]))
    video,audio=info['streams']
    if ((video['width'],video['height'],video['codec_name'],audio['codec_name'])!=(1080,1920,'h264','aac')
            or not 45<=length<=90 or abs(float(video['duration'])-float(audio['duration']))>.15):
        raise ValueError('Invalid final master')
    subs=(OUT/'captions.en.srt').read_text().strip().split('\n\n')
    if ' '.join(c.split('\n',2)[2] for c in subs).split()!=data['narration'].split():
        raise ValueError('SRT differs from narration')
    report=json.loads((OUT/'speech_check.json').read_text())
    if report['match']<.72:
        raise ValueError('Narration drift')
    # Decode the complete file. Test speech before the music mix so wind cannot mask a gap.
    for path,options,marker in [
        (movie,['-vf','scale=216:384,blackdetect=d=0.65:pix_th=0.03,freezedetect=n=-60dB:d=2.8'],'black_start:|freeze_start:'),
        (OUT/'voice.mp3',['-af','silencedetect=n=-48dB:d=3.2'],'silence_start:')]:
        result=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-xerror','-i',str(path),*options,
                               '-f','null','-'],stderr=subprocess.PIPE,text=True,check=True)
        if re.search(marker,result.stderr):
            raise ValueError('Long black frame, freeze or silence in '+path.name)
    write(OUT/'quality.json',dict(duration_s=length,subtitle_cues=len(subs),
                                 speech=report,media_check='passed'))
    print('Approved video, audio, captions and metadata')

def receipt():
    run=os.getenv('GITHUB_RUN_ID','local')
    if FILE.exists():
        cache.save(FILE,run)
    def read(name):
        path=OUT/name
        return json.loads(path.read_text()) if path.exists() else {}
    data=read('selected.json')
    usage=read('api_usage.json') or []
    publication=read('publication.json')
    media=read('quality.json')
    report=dict(run_id=run,attempt=os.getenv('GITHUB_RUN_ATTEMPT'),
        code=os.getenv('HISTORY_CODE_SHA'),template=TEMPLATE,
        prompt=data.get('prompt_version'), title=data.get('title'),
        opening=(data.get('narration') or '').strip().split('\n')[0][:150],
        script_hash=cache.digest(data.get('narration')),
        sources=data.get('verified_sources',[]),
        source_method=data.get('auto_verification',{}).get('method'),
        voice_model=os.getenv('FISH_AUDIO_MODEL'),voice_fingerprint=cache.digest(os.getenv('FISH_AUDIO_VOICE_ID',''))[:12],
        duration_s=media.get('duration_s'),media_check=media.get('media_check'),
        estimated_usd=round(estimated_total(),6),unpriced_responses=sum(r.get('estimated_usd') is None for r in usage),
        rate_note='Repository estimates, excluding runner and calls without receipts.',
        calls=usage,publication=publication,captions=read('cc.json').get('status','not_attempted'))
    write(OUT/'manifest.json',report)
    if publication.get('id'):
        write(Path('records')/f'{run}.json',report)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            f.write(f"\n### {BRAND} / {TEMPLATE}\n\n")
            if publication.get('id'):
                status = publication['privacy']
                if publication.get('confirmed') is False:
                    status = 'Unconfirmed delivery, check Studio before any retry'
                elif publication.get('publish_at') and status == 'private':
                    status = f"Scheduled {publication['publish_at']}"
                f.write(f"[Video](https://youtu.be/{publication['id']}) · {status}\n\n")
            else:
                f.write("No upload receipt. Check YouTube before retrying an interrupted upload.\n\n")
            f.write(f"Captions {report['captions']} · Estimated API USD {report['estimated_usd']:.4f} · {len(report['sources'])} sources\n")

if __name__=='__main__':
    if sys.argv[1] == 'prepare':
        prepare(require_prior_usage=int(os.getenv('GITHUB_RUN_ATTEMPT', '1')) > 1)
    else:
        {'quality':quality, 'receipt':receipt}[sys.argv[1]]()
