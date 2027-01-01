"""From an episode file to a finished video. Costs nothing: voice, drawing, sound and checks all run on this machine.

    python -m studio.film shorts/pompeii.py sheet      # look at it with estimated timing (sheet.jpg)
    python -m studio.film shorts/pompeii.py at 3.2 8   # single full-size frames (at_*.jpg)
    python -m studio.film shorts/pompeii.py voice      # speak and check every line
    python -m studio.film shorts/pompeii.py cover      # cover.jpg
    python -m studio.film shorts/pompeii.py make       # the finished video and all files for YouTube
Everything lands in output/<id>/.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if __name__ == '__main__' or os.environ.get('HR_EPISODE'):
    _path = Path(os.environ.get('HR_EPISODE') or sys.argv[1])
    os.environ['HR_EPISODE'] = str(_path)                # worker processes find the same size
    os.environ['HR_SIZE'] = '1920x1080' if 'films' in _path.parts else '1080x1920'

from concurrent.futures import ProcessPoolExecutor
import multiprocessing

import cv2
import numpy as np

from .cut import CAPTION_Y, GOLD, H, ROOT, W, WHITE, WIDE, Frame, Scene, eo, guess, load, plain

FPS = 30 if WIDE else 60
TITLE_MAX, SHORT, LONG = 90, (18, 34), (240, 900)       # Shorts over 34 s got a fifth of the views (1 January 2027)
FOOT = 'Narration is AI-generated. Visuals are original computer drawings based on the sources above, not real footage.'


def out_of(module):
    folder = ROOT / 'output' / module.ID
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def scene_of(module, lengths=None):
    lines = [(c, s, g * (1.35 if WIDE else 1)) for c, s, g in module.LINES]      # a long film needs room to breathe
    if lengths is None:
        saved = out_of(module) / 'lengths.json'
        key = [plain(s or c) for c, s, _ in lines]
        old = json.loads(saved.read_text()) if saved.exists() else {}
        lengths = old['lengths'] if old.get('lines') == key else guess(lines)
    return Scene(module.ID, lines, module.draw, lengths, tail=getattr(module, 'ENDING', 2.4 if WIDE else .30))


def raw(scene, t, words=True):
    f = Frame(scene, t, FPS)
    f.clean = not words
    scene.draw(f)
    return f.done()


_first = {}


def picture(scene, t):
    """One finished frame: drawing, captions, and in a Short the melt back into the first frame."""
    f = Frame(scene, t, FPS)
    scene.draw(f)
    caption(f)
    img = f.done()
    left = scene.total - t
    if WIDE:
        k = min(1., left / 1.1)                          # no fade-in: the first frame is also the preview
        return img if k >= 1 else cv2.convertScaleAbs(img, alpha=max(0., k))
    if left < .22:
        if scene.name not in _first:
            _first[scene.name] = raw(scene, 0.)
        k = 1 - left / .22
        img = cv2.addWeighted(img, 1 - k, _first[scene.name], k, 0)
    return img


def caption(f):
    if f.clean:
        return
    x, size0, room = f.s, 62 if WIDE else 78, 1560 if WIDE else 930
    for a, b, text in f.scene.caps:
        if a <= f.t < b:
            words = [(w, i % 2 == 1) for i, w in enumerate(text.split('*')) if w]
            size = min(size0, size0 * room / sum(x.width(w, size0) for w, _ in words)) * (.88 + .12 * eo((f.t - a) / .12))
            at = W / 2 - sum(x.width(w, size) for w, _ in words) / 2
            for w, strong in words:
                x.text(w, at, CAPTION_Y, size, GOLD if strong else WHITE, align='l', outline=.17)
                at += x.width(w, size)


# --- looking at it --------------------------------------------------------------
def sheet(module, times=None, columns=None, name='sheet.jpg'):
    s = scene_of(module)
    times = times or [t for a, b in s.q if b > a for t in ((a + .15, b - .1) if not WIDE else (b - .15,))]
    size, columns = ((480, 270), columns or 5) if WIDE else ((324, 576), columns or 8)
    cells = []
    for t in times:
        cell = cv2.resize(picture(s, min(t, s.total - .3)), size, interpolation=cv2.INTER_AREA)
        cv2.putText(cell, f'{t:.1f}', (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (90, 255, 90), 2)
        cells.append(cell)
    pages, per = [], columns * (6 if WIDE else 3)
    for p in range(0, len(cells), per):
        page = cells[p:p + per]
        page += [np.zeros_like(cells[0])] * (-len(page) % columns)
        path = out_of(module) / (name if p == 0 else name.replace('.jpg', f'_{p // per + 1}.jpg'))
        cv2.imwrite(str(path), np.vstack([np.hstack(page[i:i + columns]) for i in range(0, len(page), columns)]), [1, 88])
        pages.append(path)
    print(f'{s.total:.1f}s', *pages)


def cover(module):
    f = Frame(scene_of(module), 0., FPS)
    module.cover(f)
    path = out_of(module) / 'cover.jpg'
    img = f.done()
    if WIDE:
        img = cv2.resize(img, (1280, 720), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(path), img, [1, 92])
    return path


# --- narration ------------------------------------------------------------------
def narrate(module):
    from . import voice
    folder = out_of(module) / 'voice'
    texts = [plain(s or c) for c, s, _ in module.LINES]
    takes = [voice.line(t, folder, speed=1.04 if WIDE else voice.SPEED) if t else np.zeros(0, np.float32) for t in texts]
    lengths = [len(x) / voice.RATE for x in takes]
    (out_of(module) / 'lengths.json').write_text(json.dumps(dict(lines=texts, lengths=lengths)))
    return takes, lengths


def pacing(scene):
    """The rules that keep people watching."""
    wrong, q = [], scene.q
    lo, hi = LONG if WIDE else SHORT
    if not lo <= scene.total <= hi:
        wrong.append(f'Running time {scene.total:.0f}s is outside {lo}-{hi}s')
    if q[0][0] > .35:
        wrong.append('First word comes too late')
    for i, ((_, end), (start, _)) in enumerate(zip(q, q[1:])):
        if start - end > (3.2 if WIDE else 1.0):
            wrong.append(f'{start - end:.1f}s of silence before line {i + 2}')
    for a, b in q:
        if b - a > (9.5 if WIDE else 5.6):
            wrong.append(f'One line runs {b - a:.1f}s')
    for _, _, text in scene.caps:
        if len(text.replace('*', '').split()) > (11 if WIDE else 8):
            wrong.append('Caption too long: ' + text)
    return wrong


# --- render ---------------------------------------------------------------------
_job = None


def _part(job):
    global _job
    path, lengths, start, stop, target = job
    if _job is None:
        cv2.setNumThreads(1)
        module = load(path)
        _job = scene_of(module, lengths)
    partial = str(target) + '.tmp.mp4'
    command = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
               '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', partial]
    p = subprocess.Popen(command, stdin=subprocess.PIPE)
    for i in range(start, stop):
        p.stdin.write(cv2.cvtColor(picture(_job, i / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError('Encoding failed')
    os.replace(partial, target)
    return str(target)


def render(path, scene, lengths, folder, audio, target):
    frames, workers = round(scene.total * FPS), max(1, os.cpu_count() or 1)
    os.environ['OMP_NUM_THREADS'] = '1'
    pieces = max(workers * 3, frames // 400)
    edges = [frames * i // pieces for i in range(pieces + 1)]
    jobs = [(str(path), lengths, a, b, folder / f'part{i:03d}.mp4') for i, (a, b) in enumerate(zip(edges, edges[1:]))]
    # Fresh processes: a forked copy of a process that has used OpenMP can hang for ever.
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context('spawn')) as pool:
        parts = list(pool.map(_part, jobs))
    listing = folder / 'parts.txt'
    listing.write_text(''.join(f"file '{Path(p).resolve()}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(listing), '-i', str(audio), '-map', '0:v', '-map', '1:a',
                    '-c', 'copy', '-t', f'{scene.total:.4f}', '-movflags', '+faststart', '-metadata:s:a:0', 'language=eng', str(target)], check=True)
    for p in parts:
        os.unlink(p)


# --- checks on the finished file --------------------------------------------------
def decoded(path):
    probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-show_entries',
                                                'stream=codec_type,width,height,nb_read_packets:format=duration', '-of', 'json', str(path)], text=True))
    video = next(s for s in probe['streams'] if s['codec_type'] == 'video')
    errors = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'null', '-'], capture_output=True, text=True).stderr.strip()
    return float(probe['format']['duration']), (video['width'], video['height']), int(video['nb_read_packets']), errors, len(probe['streams'])


def loudness(path):
    report = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=framelog=quiet:peak=true', '-f', 'null', '-'],
                            capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', report)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', report)[-1])


def movement(path):
    """Share of half-second steps in which the picture visibly changes, and the emptiest picture."""
    raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vf', 'fps=2,scale=64:64', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'],
                          capture_output=True, check=True).stdout
    frames = np.frombuffer(raw_, np.uint8).reshape(-1, 64, 64).astype(np.int16)[1:-2]
    return float((abs(np.diff(frames, axis=0)).mean((1, 2)) > .25).mean()), float(frames.std((1, 2)).min())


# --- everything YouTube needs -------------------------------------------------------
def stamp(t):
    ms = max(0, round(t * 1000))
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def description(module, scene):
    text = module.ABOUT.strip()
    chapters = getattr(module, 'CHAPTERS', None)
    if chapters:
        marks = [(0. if n == 0 else scene.q[i][0], name) for n, (i, name) in enumerate(sorted(chapters.items()))]
        text += '\n\n' + '\n'.join(f'{int(t // 60)}:{int(t % 60):02d} {name}' for t, name in marks)
    text += '\n\nSources:\n' + '\n'.join(dict.fromkeys(url for _, url in module.SOURCES)) + '\n\n' + FOOT
    return text + '\n\n' + ' '.join(('' if WIDE else '#Shorts ').split() + ['#' + t.replace(' ', '') for t in module.TAGS[:3]])


def make(path):
    module = load(path)
    folder = out_of(module)
    work = folder / 'work'
    work.mkdir(exist_ok=True)
    takes, lengths = narrate(module)
    scene = scene_of(module, lengths)
    broken = pacing(scene)
    if broken:
        raise RuntimeError('; '.join(broken))
    print(f'{module.ID}: {scene.total:.1f}s, {len(scene.q)} lines', flush=True)
    from . import sound
    mix = sound.Mix(scene.total, sum(map(ord, module.ID)), scene.q, loop=not WIDE)
    module.sound(mix)
    levels = sound.finish(mix, takes, work, work / 'mix.m4a')
    movie = folder / 'video.mp4'
    render(path, scene, lengths, work, work / 'mix.m4a', movie)
    poster = cover(module)
    seconds, size, frames, errors, streams = decoded(movie)
    lufs, peak = loudness(movie)
    moving, contrast = movement(movie)
    report = dict(id=module.ID, duration=round(seconds, 2), size=size, frames=frames, loudness=lufs, peak=peak, moving=round(moving, 3),
                  darkest_contrast=round(contrast, 1), cover_bytes=poster.stat().st_size, **levels)
    problems = [name for name, bad in dict(
        decoding=bool(errors), size=size != (W, H), frames=abs(frames - scene.total * FPS) > 1, length=abs(seconds - scene.total) > .1,
        loudness=not -15.5 <= lufs <= -12.5, peak=peak > -.5, voice_buried=levels['voice_db'] - levels['bed_db'] < 6,
        frozen_picture=moving < .80, empty_picture=contrast < 3, cover=not 20_000 < report['cover_bytes'] < 2_000_000, audio=streams != 2).items() if bad]
    report.update(passed=not problems, problems=problems)
    write = lambda name, data: (folder / name).write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    write('quality.json', report)
    print(json.dumps(report), flush=True)
    if problems:
        raise RuntimeError('Quality check failed: ' + ', '.join(problems) + ' ' + errors[:300])
    write('subtitles.srt', '\n'.join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{text.replace('*', '')}\n" for i, (a, b, text) in enumerate(scene.caps, 1)))
    write('youtube.json', dict(id=module.ID, title=module.TITLE, description=description(module, scene), tags=module.TAGS + ['History', 'History Reborn'],
                               seconds=round(seconds, 2)))
    write('script.txt', '\n'.join(plain(s or c) for c, s, _ in module.LINES if c))
    return folder


if __name__ == '__main__':
    path, what, *rest = [*sys.argv[1:], 'sheet'][:max(2, len(sys.argv) - 1)]
    if what == 'make':
        try:
            make(path)
        except Exception as problem:                     # one readable line in the Actions summary
            if os.getenv('GITHUB_ACTIONS'):
                print(f'::error title={path}::{type(problem).__name__}: ' + str(problem).replace('\n', ' ')[:600], flush=True)
            raise
    else:
        episode = load(path)
        if what == 'sheet':
            sheet(episode, [float(t) for t in rest] or None)
        elif what == 'at':
            for t in rest:
                name = out_of(episode) / f'at_{t}.jpg'
                cv2.imwrite(str(name), picture(scene_of(episode), float(t)), [1, 92])
                print(name)
        elif what == 'voice':
            print(sum(narrate(episode)[1]))
        elif what == 'cover':
            print(cover(episode))
