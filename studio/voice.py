"""Local narration. No API and no per-video cost: Supertonic 3 speaks, Whisper checks every line."""
from difflib import SequenceMatcher
import hashlib
import os
from pathlib import Path
import re
import tarfile
import time
import urllib.request

import numpy as np
import soundfile as sf

RATE = 44100
MODELS = Path(os.getenv('HR_MODELS', Path.home() / '.cache' / 'history-reborn-models'))
BASE = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/'
PACKS = {
    'speech': ('tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2', '82fa96f91c4ef8abaae3a14a3f4153facf88bed821d1f7331cec2700f432c427'),
    'check': ('asr-models/sherpa-onnx-whisper-base.en.tar.bz2', '475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542'),
}
SPEAKER, SPEED, STEPS = 5, 1.10, 24
_tts = _asr = None


def fetch(name):
    """Download a pinned model pack once and verify its fingerprint."""
    url, digest = PACKS[name]
    folder = MODELS / Path(url).name.replace('.tar.bz2', '')
    if (folder / '.ready').exists():
        return folder
    MODELS.mkdir(parents=True, exist_ok=True)
    archive = MODELS / Path(url).name
    for wait in (5, 20, 60, 0):
        try:
            urllib.request.urlretrieve(BASE + url, archive)
            break
        except OSError:
            if not wait:
                raise
            time.sleep(wait)
    actual = hashlib.sha256(archive.read_bytes()).hexdigest()
    if actual != digest:
        archive.unlink()
        raise RuntimeError(f'Unexpected {name} model fingerprint')
    with tarfile.open(archive) as tar:
        tar.extractall(MODELS, filter='data')
    archive.unlink()
    (folder / '.ready').touch()
    return folder


def _speaker():
    global _tts
    if _tts is None:
        import sherpa_onnx as so
        d = str(fetch('speech')) + '/'
        model = so.OfflineTtsSupertonicModelConfig(
            duration_predictor=d + 'duration_predictor.int8.onnx', text_encoder=d + 'text_encoder.int8.onnx',
            vector_estimator=d + 'vector_estimator.int8.onnx', vocoder=d + 'vocoder.int8.onnx', tts_json=d + 'tts.json',
            unicode_indexer=d + 'unicode_indexer.bin', voice_style=d + 'voice.bin')
        _tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=model, num_threads=2)))
        if _tts.sample_rate != RATE:
            raise RuntimeError('Unexpected voice sample rate')
    return _tts


def _listener():
    global _asr
    if _asr is None:
        import sherpa_onnx as so
        d = str(fetch('check')) + '/base.en-'
        _asr = so.OfflineRecognizer.from_whisper(encoder=d + 'encoder.int8.onnx', decoder=d + 'decoder.int8.onnx',
                                                 tokens=d + 'tokens.txt', language='en', task='transcribe', num_threads=2)
    return _asr


def _speak(text, speed=SPEED):
    import sherpa_onnx as so
    g = so.GenerationConfig()
    g.sid, g.speed, g.num_steps, g.extra = SPEAKER, speed, STEPS, {'lang': 'en'}
    x = np.array(_speaker().generate(text, g).samples, np.float32)
    loud = np.flatnonzero(abs(x) > .007)
    if len(loud) < 100:
        raise RuntimeError('Silent narration')
    x = x[max(0, loud[0] - 700):loud[-1] + 2600].copy()
    x[:200] *= np.linspace(0, 1, 200)
    x[-900:] *= np.linspace(1, 0, 900)
    return x * min(.12 / np.sqrt((x ** 2).mean()), .93 / abs(x).max())


def hear(x):
    from scipy.signal import resample_poly
    y = np.concatenate([np.zeros(4000, np.float32), resample_poly(x, 160, 441).astype(np.float32), np.zeros(24000, np.float32)])
    s = _listener().create_stream()
    s.accept_waveform(16000, y)
    _listener().decode_stream(s)
    # On very short lines the listener can get stuck repeating a word. That is its fault, not the narrator's.
    return re.sub(r'\b(\w+)(?:[ ,.]+\1\b){3,}', '', s.result.text, flags=re.I).strip()


ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    """Spoken US English for a whole number."""
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ('' if n % 10 == 0 else '-' + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + words(n % 100))
    for size, name in ((10 ** 12, 'trillion'), (10 ** 9, 'billion'), (10 ** 6, 'million'), (1000, 'thousand')):
        if n >= size:
            return words(n // size) + ' ' + name + ('' if n % size == 0 else ' ' + words(n % size))


def spoken(text):
    """Turn figures into words so the narrator never misreads them."""
    text = text.replace('%', ' percent').replace('°F', ' degrees Fahrenheit').replace('°', ' degrees').replace('&', 'and')
    text = re.sub(r'\$([\d,.]+)( (?:million|billion|trillion))?', r'\1\2 dollars', text)
    text = re.sub(r'(\d),(?=\d{3})', r'\1', text)
    text = re.sub(r'(\d+)\.(\d+)', lambda m: words(m[1]) + ' point ' + ' '.join(ONES[int(c)] for c in m[2]), text)
    return re.sub(r'\d+', lambda m: words(m[0]), text)


ORDINAL = dict(zip('1st 2nd 3rd 5th 8th 9th 12th 20th 21st 22nd 23rd 30th 31st'.split(),
                   'first second third fifth eighth ninth twelfth twentieth twenty-first twenty-second twenty-third thirtieth thirty-first'.split()))


def _years(text):
    """The listener writes 1937 for a spoken year."""
    text = re.sub(r'\b(1[1-9]|20)(\d\d)\b', lambda m: words(m[1]) + (' hundred' if m[2] == '00' else (' oh ' if m[2][0] == '0' else ' ') + words(m[2])), text)
    return re.sub(r'\b(\d+)(?:st|nd|rd|th)\b', lambda m: ORDINAL.get(m[0], words(m[1]) + 'th'), text.lower())


def match(heard, text):
    return max(SequenceMatcher(None, _plain(h), _plain(text)).ratio() for h in (heard, _years(heard)))


def _plain(text):
    text = spoken(text.lower().replace('-', ' ')).lower().replace('point five', 'and a half')
    return re.sub(r'[^a-z]', '', text)


def line(text, folder, takes=10, floor=.80, speed=SPEED):
    """Best of a few takes, cached by text. A garbled line stops the video."""
    text = spoken(text)
    key = hashlib.sha256(f'{text}|{SPEAKER}|{speed:.2f}|{STEPS}'.encode()).hexdigest()[:20]
    path = Path(folder) / (key + '.wav')
    if not path.exists():
        best = (-1, None, '')
        for take in range(takes):                        # a hair slower or faster often frees a line that keeps failing
            x = _speak(text, speed * (1, 1, 1, .95, 1.05)[take % 5])
            heard = hear(x)
            score = match(heard, text)
            if score > best[0]:
                best = (score, x, heard)
            if score > .96 or (take >= 3 and best[0] >= .90):
                break
        if best[0] < floor:
            raise RuntimeError(f'Unclear narration ({best[0]:.2f}): {text!r} heard as {best[2]!r}')
        path.parent.mkdir(parents=True, exist_ok=True)
        sf.write(path, best[1], RATE)
        print(f'voice {best[0]:.2f} {len(best[1]) / RATE:.2f}s {text}', flush=True)
    return sf.read(path, dtype='float32')[0]
