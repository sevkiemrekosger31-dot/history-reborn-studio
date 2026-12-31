"""Everything that talks to YouTube, for Shorts and films alike. One upload per episode, logged in records/.

    python publish.py pick shorts        # choose the next episode, checked against the channel itself
    python publish.py reserve films      # write the reservation to main before the first byte leaves
    python publish.py upload shorts      # upload once, then captions and cover
    python publish.py record shorts      # save the receipt to main
    python publish.py covers shorts      # covers YouTube refused earlier
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time

import stock

ROOT = Path(__file__).resolve().parent
RECEIPT = Path('output/publication.json')


def title_of(kind, name):
    """The title straight from the episode file, without loading any drawing library."""
    import ast
    tree = ast.parse((ROOT / kind / f'{name}.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'TITLE':
            return ast.literal_eval(node.value)
    raise ValueError(f'{name} has no TITLE')


def uploaded_titles(youtube):
    channel = youtube.channels().list(part='contentDetails', mine=True).execute()['items'][0]
    playlist, page, titles = channel['contentDetails']['relatedPlaylists']['uploads'], None, []
    while True:
        result = youtube.playlistItems().list(part='snippet', playlistId=playlist, maxResults=50, pageToken=page).execute()
        titles += [item['snippet']['title'] for item in result.get('items', [])]
        page = result.get('nextPageToken')
        if not page:
            return titles


def pick(kind):
    from upload_youtube import get_youtube, verify_channel
    youtube = get_youtube()
    verify_channel(youtube)
    name = stock.choose(kind, lambda n: title_of(kind, n), uploaded_titles(youtube))
    if not name:
        print('::error::The shelf is empty. Nothing is published until new episodes arrive.')
    stock.output(episode=name)


def folder(name):
    """Where studio.film put the finished episode."""
    ready = Path('output') / name
    report = json.loads((ready / 'quality.json').read_text())
    if not report.get('passed') or report.get('id') != name:
        raise RuntimeError('The quality check has not passed for this episode')
    return ready


def push(path, message):
    git = lambda *a: subprocess.run(['git', *a], check=True)
    git('config', 'user.name', 'github-actions[bot]')
    git('config', 'user.email', '41898282+github-actions[bot]@users.noreply.github.com')
    git('add', str(path))
    if subprocess.run(['git', 'diff', '--cached', '--quiet']).returncode == 0:
        return
    git('commit', '-m', message)
    for wait in (2, 6, 15, 30, 0):
        try:
            git('pull', '--rebase', 'origin', 'main')
            git('push', 'origin', 'HEAD:main')
            return
        except subprocess.CalledProcessError:
            if not wait:
                raise
            time.sleep(wait)


def record_path(kind, name):
    return Path('records') / (f'film-{name}.json' if kind == 'films' else os.environ['GITHUB_RUN_ID'] + '.json')


def record(kind, name, **extra):
    ready = Path('output') / name
    read = lambda p: json.loads(p.read_text()) if p.exists() else None
    meta = read(ready / 'youtube.json') or {}
    row = dict(kind=kind, episode=name, title=meta.get('title', title_of(kind, name)), run_id=os.getenv('GITHUB_RUN_ID'), attempt=os.getenv('GITHUB_RUN_ATTEMPT'),
               code=os.getenv('GITHUB_SHA'), duration_s=meta.get('seconds'), quality=read(ready / 'quality.json'), estimated_usd=0, **extra)
    row['publication'] = read(RECEIPT)
    path = record_path(kind, name)
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(row, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return path


def reserve(kind, name):
    """A film is only ever tried once. If this line cannot be saved, nothing is uploaded."""
    path = record_path(kind, name)
    if path.exists():
        raise RuntimeError('This film already has a record. Check YouTube Studio before any retry.')
    folder(name)
    push(record(kind, name, day=os.environ['DAY'], status='reserved'), f'Reserve film {name}')


def set_cover(youtube, video_id, path, pauses=(0, 10, 30, 60)):
    from googleapiclient.http import MediaFileUpload
    note = ''
    for pause in pauses:
        time.sleep(pause)
        try:
            youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(path), mimetype='image/jpeg')).execute(num_retries=2)
            return 'accepted'
        except Exception as exc:
            note = 'refused_' + str(getattr(getattr(exc, 'resp', None), 'status', type(exc).__name__))
    print(f'::warning::Cover {note}. The next Short tries again. Do not upload the video again.')
    return note


def age(stamp):
    """Seconds since an upload. Unknown counts as old."""
    try:
        at = datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))
    except ValueError:
        return float('inf')
    return (datetime.now(timezone.utc) - (at if at.tzinfo else at.replace(tzinfo=timezone.utc))).total_seconds()


def covers():
    """Covers YouTube refused earlier, for example before the channel was verified by phone. Only ever sets a cover."""
    late = []
    for path in sorted(Path('records').glob('*.json')):
        row = json.loads(path.read_text(encoding='utf-8'))
        sent = row.get('publication') or {}
        young = age(sent.get('uploaded_at')) < 3600
        # A cover set while YouTube still works on the video is accepted, but the channel page keeps a frame. So wait an hour.
        if row.get('episode') and sent.get('id') and sent.get('cover') and sent['cover'] != 'accepted' and not young:
            late.append((sent.get('uploaded_at') or '', path, row))
    if not late:
        return print('Every cover is in place')
    import upload_youtube as up
    youtube = up.get_youtube()
    up.verify_channel(youtube)
    for _, path, row in sorted(late, key=lambda x: x[0])[-4:]:
        name = row['episode']
        subprocess.run([sys.executable, '-m', 'studio.film', f"{row['kind']}/{name}.py", 'cover'], check=True)
        if set_cover(youtube, row['publication']['id'], Path('output') / name / 'cover.jpg', (0, 10)) != 'accepted':
            return                                       # refused for the whole channel: no use asking for the others
        row['publication']['cover'] = 'accepted'
        path.write_text(json.dumps(row, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        push(path, f'Cover of {name} is in place')
        print(f'Cover of {name} is in place')


def upload(kind, name):
    if os.getenv('GITHUB_REF') != 'refs/heads/main' or os.getenv('YOUTUBE_PRIVACY') != 'public':
        raise RuntimeError('Upload not authorized for this run')
    ready = folder(name)
    meta = json.loads((ready / 'youtube.json').read_text(encoding='utf-8'))
    if meta['id'] != name or meta['title'] != title_of(kind, name):
        raise RuntimeError('Metadata belongs to another episode')
    if kind == 'shorts' and not os.getenv('PLANNED_RELEASE'):
        raise RuntimeError('Missing production release key')
    if kind == 'films':
        saved = json.loads(record_path(kind, name).read_text())
        if saved.get('status') != 'reserved' or saved.get('run_id') != os.environ['GITHUB_RUN_ID']:
            raise RuntimeError('This run holds no reservation')
    import upload_youtube as up
    youtube = up.get_youtube()
    up.verify_channel(youtube)
    plan = stock.film_plan(os.environ['DAY'], datetime.now(timezone.utc)) if kind == 'films' else None
    movie = ready / 'video.mp4'
    up.upload_video(youtube, movie, meta, plan)
    video_id = json.loads(RECEIPT.read_text())['id']
    Path('output/captions.en.srt').write_text((ready / 'subtitles.srt').read_text(encoding='utf-8'), encoding='utf-8')
    captions = up.attach_captions(video_id)
    if kind == 'films':
        cover = set_cover(youtube, video_id, ready / 'cover.jpg')
    else:
        from short_cover import attach
        cover = attach(youtube, 'h', video_id, movie, meta['title'])
    receipt = json.loads(RECEIPT.read_text())
    receipt.update(captions=captions, cover=cover)
    RECEIPT.write_text(json.dumps(receipt, indent=2))
    line = f"### {meta['title']}\nhttps://youtu.be/{video_id} · {receipt.get('publish_at') or 'now'} · captions {captions} · cover {cover}"
    print(line)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
            print(line, file=f)


def main(what, kind):
    if kind not in ('shorts', 'films'):
        raise SystemExit('shorts or films?')
    if what == 'pick':
        return pick(kind)
    if what == 'covers':
        return covers()
    name = os.environ['EPISODE']
    if name not in stock.queue(kind):
        raise RuntimeError('Unknown episode ' + name)
    if what == 'reserve':
        reserve(kind, name)
    elif what == 'upload':
        upload(kind, name)
    elif what == 'record':
        extra = dict(day=os.environ['DAY'], status='uploaded' if RECEIPT.exists() else 'unconfirmed') if kind == 'films' else {}
        if RECEIPT.exists() or kind == 'films':
            push(record(kind, name, **extra), f'Save HistoryReborn delivery record for {name}')
    else:
        raise SystemExit('pick, reserve, upload, record or covers?')


if __name__ == '__main__':
    main(*sys.argv[1:3])
