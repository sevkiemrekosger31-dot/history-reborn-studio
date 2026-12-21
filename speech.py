"""Align approved words to one ASR pass. Never copy recognized spelling into captions."""
import math
import re
import unicodedata
from difflib import SequenceMatcher
from editorial import FILLER, PRONUNCIATION

def norm(s):
    s = unicodedata.normalize('NFKD',s).casefold()
    return ''.join(c for c in s if c.isalnum())

def align(script, timed, length):
    original = script.split()
    target = [norm(w) for w in original]
    heard = [norm(w) for _,_,w in timed]
    text = ' '.join(w for _,_,w in timed)
    if FILLER.search(text) or re.search(
            r'intimate[, ]+curious|measured[, ]+observant|building quiet tension|soft[, ]+reflective|somber and restrained',
            text, re.I):
        raise ValueError('Possible spoken stage direction')
    if (not timed or not original or timed[0][0]>2 or timed[-1][1]<length-3.5 or
            any(not 0<=a<b<=length for a,b,_ in timed) or
            any(b[0]<a[0] or b[0]-a[1]>3 for a,b in zip(timed,timed[1:]))):
        raise ValueError('Incomplete or non-monotone word timestamps')
    matcher = SequenceMatcher(None,target,heard,autojunk=False)
    ratio = matcher.ratio()
    if ratio<.72:
        raise ValueError(f'Voice does not match approved script ({ratio:.0%})')
    anchors = {}
    uncertain = []
    for tag,i,j,k,l in matcher.get_opcodes():
        if tag == 'equal':
            anchors.update({i+x: timed[k+x][0] for x in range(j-i)})
            continue
        if max(j-i,l-k)>=9 or (tag in ('insert','delete') and max(j-i,l-k)>=5):
            raise ValueError('Unexpected phrase or missing speech')
        if tag == 'replace' and k < len(timed):
            anchors[i] = timed[k][0]
        for x in range(i,j):
            word = original[x].strip('.,!?“”"’')
            if word.split("'")[0] in PRONUNCIATION or (word[:1].isupper() and len(word)>2):
                uncertain.append(dict(script=word,heard=' '.join(row[2] for row in timed[k:l])))
    if not anchors:
        raise ValueError('No speech anchors')
    anchors[0] = timed[0][0]
    anchors[len(target)] = timed[-1][1]
    keys = sorted(anchors)
    aligned = []
    for i,j in zip(keys,keys[1:]):
        t = anchors[i]
        width = (anchors[j]-t)/(j-i)
        if width<.012:
            raise ValueError('Inconsistent word timings')
        for x in range(i,j):
            start = t + width*(x-i)
            end = start + width
            aligned.append((start,end,original[x]))
    return aligned, dict(match=round(ratio,4),check_spelling=uncertain,words=len(original))

def srt_time(seconds):
    h,r = divmod(round(seconds*1000),3600000)
    m,r = divmod(r,60000)
    s,ms = divmod(r,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def srt(aligned):
    cues = []
    buf = []
    for i,(start,end,word) in enumerate(aligned):
        if not buf:
            begin = start
        buf.append(word)
        next_word = aligned[i+1][2] if i+1<len(aligned) else ''
        if (not next_word or len(' '.join([*buf,next_word]))>40 or
            (end-begin>=1 and re.search(r'[.!?,;:][”"]?$',word)) or end-begin>=3.6):
            cues.append(f'{len(cues)+1}\n{srt_time(begin)} --> {srt_time(end)}\n'+' '.join(buf))
            buf=[]
    return '\n\n'.join(cues)+'\n'
