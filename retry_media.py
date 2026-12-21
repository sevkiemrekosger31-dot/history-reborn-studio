"""Only the same Actions run can restore its media. No credentials stored."""
import hashlib
import json
import os
from pathlib import Path

ROOT = Path('.history_retry')

def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def save(path, key):
    if not os.getenv('HISTORY_RETRY'):
        return
    ROOT.mkdir(exist_ok=True)
    payload = path.read_bytes()
    (ROOT / path.name).write_bytes(payload)
    (ROOT / (path.name+'.key')).write_text(digest([key,hashlib.sha256(payload).hexdigest()]))

def restore(path, key):
    if not os.getenv('HISTORY_RETRY'):
        return False
    cached = ROOT/path.name
    stamp = ROOT/(path.name+'.key')
    if not cached.is_file() or not stamp.is_file():
        return False
    payload = cached.read_bytes()
    if stamp.read_text() != digest([key,hashlib.sha256(payload).hexdigest()]):
        return False
    path.write_bytes(payload)
    print('Reused verified media:',path.name)
    return True
