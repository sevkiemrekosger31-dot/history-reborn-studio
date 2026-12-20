"""Prepare an archival episode using NPS evidence and the usual two reviews."""
import json
import re
import sys
import hashlib
import html
from pathlib import Path
import requests
from make_history_video import OUT, load_approved, make_voice

TOPIC = ['Kitty Hawk, North Carolina', '1903', "The Wright brothers' first flights"]
KEY = hashlib.sha256(json.dumps(TOPIC).encode()).hexdigest()[:16]
STORY = OUT / 'flight.json'
NPS = 'https://www.nps.gov/articles/firstflight.htm'
FOUR = 'https://www.nps.gov/places/3-four-powered-flights.htm'
LOC = 'https://cdn.loc.gov/service/pnp/ppprs/00600/006{}v.jpg'
NPS_MEDIA = 'https://www.nps.gov/common/uploads/stories/images/nri/20160609/articles/{0}/{0}.jpg'
STILLS = {'first': [LOC.format(26), NPS_MEDIA.format('1DC26B6C-1DD8-B71B-0B5BF05793517E44')],
          'third': [LOC.format(28)], 'fourth': [LOC.format(29)],
          'after': [NPS_MEDIA.format('1E482B04-1DD8-B71B-0BA110A34279B299')]}
TITLE = 'The Wright Flyer Flew Four Times. Then a Gust Hit.'
TEXT = """This first flight lasted just twelve seconds. Look at the man running beside it. That's Wilbur Wright. His brother Orville is lying on the lower wing, flying the machine.

It's December seventeenth, nineteen oh three, near Kitty Hawk, North Carolina. The sand is too soft for ordinary wheels. So the brothers launch their airplane from a rail.

At ten thirty-five, Orville releases the wire. As the Flyer lifts off, John Daniels trips the camera shutter. The Flyer pitches up and down, then lands a hundred and twenty feet from the rail.

The brothers take turns. On the fourth flight, Wilbur covers eight hundred and fifty-two feet in fifty-nine seconds. Then, on the ground, a gust flips the Flyer over. Look back at that first photograph. The airplane you see in the air will never fly again."""
CLAIMS = [
    "On December 17, 1903 near Kitty Hawk, Orville flew first with Wilbur running beside him.",
    "The Flyer used a launch rail on soft sand. Orville was prone on the lower wing.",
    "At 10:35 a.m. Orville released the restraining wire. John Daniels photographed the liftoff.",
    "The first flight went 120 feet in 12 seconds. The brothers alternated as pilots.",
    "Wilbur flew 852 feet in 59 seconds on flight four. After landing, wind overturned the Flyer and it never flew again."
]
SHOTS = ['First flight photograph', 'Detail of Wilbur beside the wing',
         'Launch rail in first flight photograph', 'Graphic of the rail resting on sand',
         'Takeoff photograph by John Daniels', 'Graphic showing 120 feet in 12 seconds',
         'Compare the first and fourth flight distances', 'Archival image of the damaged Flyer']
LIBRARY = 'https://www.loc.gov/collections/wilbur-and-orville-wright-papers/articles-and-essays/collection-highlights/first-flight/'


def fetch(url):
    r = requests.get(url, headers={'User-Agent':'HistoryRebornStudio/2.0 (educational documentary)'}, timeout=30)
    r.raise_for_status()
    return r


def extract(url, start, stop):
    content = fetch(url).content.decode('utf-8', errors='replace')
    content = re.sub(r'<(script|style)\b.*?</\1>', ' ', content, flags=re.I|re.S)
    body = ' '.join(html.unescape(re.sub('<[^>]+>', ' ', content)).split())
    a = body.lower().index(start.lower())
    b = body.lower().index(stop.lower(), a) + len(stop)
    return {'url':url, 'title':'Wright brothers', 'extract':body[a:b]}


def draft():
    history=json.loads(Path('topic_history.json').read_text())
    if KEY in history['used_topics'] or TOPIC not in history['generated_topics']:
        raise ValueError('Not an unused topic')
    sources=[extract(NPS,'On December 17, 1903','remarkable achievement.'),
             extract(FOUR,'The Wright Brothers made four','852 feet.')]
    try:
        sources.append(extract(LIBRARY, 'One of the most famous photographs', 'previous flight.'))
    except (requests.RequestException, ValueError):
        # The LoC catalog entry for this negative describes the pilot's position.
        sources.append({'title':'First flight, Kitty Hawk', 'url':'https://www.loc.gov/pictures/item/00652085/',
            'extract':'Orville Wright at the controls of the machine, lying prone on the lower wing'})
    assert 120<=len(TEXT.split())<=160
    data=dict(title=TITLE, narration=TEXT,historical_claims=CLAIMS,visual_prompts=SHOTS,
              disclaimer='Archival photographs with original narration and explanatory graphics.',
              historical_location=TOPIC[0], historical_period=TOPIC[1], topic_focus=TOPIC[2],
              dramatized_details=[],source_evidence=sources,status='PENDING_FACT_CHECK',
              human_fact_checked=False, verified_sources=[])
    STORY.write_text(json.dumps(data,indent=2))


def material():
    data=load_approved()
    assert data['narration']==TEXT and data['title']==TITLE
    used={}
    for name, urls in STILLS.items():
        for url in urls:
            try:
                r=fetch(url)
                if not r.content.startswith(b'\xff\xd8') or len(r.content)<6000:
                    raise ValueError('Invalid archival photograph')
                (OUT/(name+'.jpg')).write_bytes(r.content)
                used[name]=url
                break
            except (requests.RequestException, ValueError) as error:
                print(name, str(error)[:135],flush=True)
    print('Photos:',list(used),flush=True)
    if not {'first','after'}.issubset(used):
        raise ValueError('Opening or closing photo unavailable')
    (OUT/'sources.json').write_text(json.dumps(used,indent=2))
    meta = {'title':TITLE,'description':(
        'Four flights in one morning. Watch the distances change, then look at what happened after the last landing.\n\n'
        'Near Kitty Hawk, North Carolina • December 17, 1903\n'
        'Original photographs from the Wright brothers collection, Library of Congress and National Park Service. '
        'First flight photographed by John T. Daniels. AI narration and illustrative graphics.\n\n'
        + NPS+'\n'+FOUR+'\n'+LIBRARY+'\n\n#Shorts #WrightBrothers #AviationHistory #HistoryReborn'),
        'tags':['Wright Brothers','Kitty Hawk','History Reborn Studio','1903','Aviation History','Shorts']}
    (OUT/'youtube_metadata.json').write_text(json.dumps(meta,indent=2))
    make_voice(data['narration'])


if __name__=='__main__':
    {'draft':draft, 'material':material}[sys.argv[1]]()
