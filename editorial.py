"""Shared editorial constraints for both draft and revision. No network access."""
import json
import re
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlparse

BRAND = 'HistoryReborn'
TEMPLATE = 'human-history-3'
PROMPT_VERSION = 'evidence-3'
TAGS = ['History', BRAND, 'Shorts']
PRONUNCIATION = {'Lowell': 'Low-uhl', 'Riis': 'Reese'}
SOURCES = {'en.wikipedia.org', 'www.nps.gov', 'www.loc.gov', 'www.choctawnation.com',
           'www.smithsonianmag.com', 'www.irishtimes.com', 'www.unesco.org',
           'www.korea.net', 'miscredirect-prod.cc.columbia.edu'}

STYLE = """Write a 135-150 word historical documentary in natural spoken American English.
Narration is ONE string of four balanced paragraphs separated with blank lines.
Choose one documented human task and one physical clue. Start inside the
action in under ten words. Name the clue in the title and first two sentences.
In the first 20 words give a real part of the answer and show whose task
changed. Never echo the question or delay the answer with a date or travelogue.
Anchor place and period in paragraph one. Trace that same task in four beats:
what someone did with the object, the constraint, how the solution worked,
and a documented result. No invented witnesses, inner thoughts or dialogue.
One surprising contrast is enough. Use restrained irony only if the record
supports it and nobody's suffering is the joke. Keep time shifts explicit.
The final image revisits the opening detail after something has changed.
End on that change. No recap, moral or pitch.
Use active verbs and fresh phrasing. No imagined people, motives, dialogue,
directions, generic suspense, Markdown, "imagine", "sources give", "reconstruction"
or production commentary. Keep illustrative details in dramatized_details and
disclaimer only. No invented quotes or links. Prefer direct or institutional sources.
Include just 1-3 essential figures in numerals. Use only supported values and units.
Omit disputed amounts, broad claims and unsupported currency conversions.
Write a plain, specific title naming the action and stakes. No hashtags.
Supply eight short visual prompts, one pair per paragraph. Each pair describes
ONE photograph. The first frame must show the clue already in use. Center it for
a close crop. The opening frame shows the opening subject immediately. Vary
angles between pairs. Preserve identity, light and attire across connected scenes.
No text in images. Return only JSON with title, narration, historical_claims (list),
dramatized_details (list), visual_prompts (eight strings), disclaimer. If the
evidence cannot support the original story return {"insufficient_evidence":true}."""

FILLER = re.compile(
    r"\b(?:imagine(?:\s|,)|(?:a |the )?reconstruction of\b|in reconstruction\b|"
    r"sources (?:give|offer|tell us|suggest several)|beyond the (?:statistics|numbers)|"
    r"(?:visual|image|camera|scene) prompt|(?:cut|pan|zoom|fade) (?:to|in|out)|"
    r"(?:the )?camera (?:pans|zooms|moves)|voice[ -]?over:|narrat(?:or|ion):|"
    r"as an ai|in conclusion\b|like and subscribe)|\*\*|[\[\]{}<>`#]", re.I)

def content(s):
    return re.findall(r"[a-z0-9]+", s.casefold())

def sentences(text):
    return re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"$])', text.strip())

def close_repeat(text):
    parts = sentences(text)
    a, b = content(parts[0]), content(parts[-1])
    if len(parts)<2 or min(len(a),len(b))<3:
        return False
    match = SequenceMatcher(None, a, b, autojunk=False)
    return (match.ratio() >= .76 or match.find_longest_match().size >= max(5,.78*min(len(a),len(b))))

def spoken_text(text):
    # Spelling hints never reach the screen. No inline emotion tokens to be read aloud.
    for word, hint in PRONUNCIATION.items():
        text = re.sub(r'\b'+re.escape(word)+r'\b', hint, text)
    return text

def link_ok(url):
    u = urlparse(url)
    return u.scheme == 'https' and u.netloc in SOURCES and len(url)<350 and not re.search(r'[\s<>]',url)

# Preserve decimal points, currency marks and percentages. Never match 17 inside 170.
VALUE = re.compile(r'(?<![\w.])(?:[$£€]\s*)?\d+(?:,\d{3})*(?:\.\d+)?(?:\s*(?:%|percent\b|dollars?\b|million\b|billion\b))?', re.I)

def numbers(text):
    def norm(value):
        s = re.sub('[,\\s]', '', value.lower()).replace('percent','%')
        return '$'+s.split('dollar')[0] if 'dollar' in s else s
    return {norm(v) for v in VALUE.findall(text)}

def evidence_map(data, reviewed=False):
    # A match proves presence only. Both reviewers still check attribution, scope and context.
    pages = data.get('source_evidence', [])
    if reviewed:
        pages = [p for p in pages if p['url'] in data.get('verified_sources',[])]
    excerpts = [(p, s) for p in pages if link_ok(p['url']) for s in sentences(p['extract'])]
    result = []
    fields = [data['title'], *sentences(data['narration']), *data.get('scene_labels', [])]
    for line in fields:
        for n in sorted(numbers(line)):
            options = [(p,s) for p,s in excerpts if n in numbers(s)]
            if not options:
                result.append(dict(number=n, line=line, url=None))
                continue
            page, sentence = max(options, key=lambda pair: len(set(content(pair[1])) & set(content(line))))
            result.append(dict(number=n, line=line, url=page['url'], kind=page.get('kind','excerpt'),
                               evidence=sentence))
    return result

def issues(data, reviewed=False):
    text = data['narration'].strip()
    problems = []
    leak = FILLER.search(data['title']+'\n'+text)
    if leak:
        problems.append('Remove production language or filler: '+leak[0].strip())
    if close_repeat(text):
        problems.append('Close with a new consequence, without repeating the opening.')
    if not 120<=len(text.split())<=175:
        problems.append('Aim for 135 to 150 spoken words.')
    if len([p for p in text.splitlines() if p.strip()]) != 4:
        problems.append('Use four paragraphs in the narration string.')
    if not data.get('historical_claims') or len(data.get('visual_prompts',[]))!=8 or not all(
            isinstance(v,str) and v.strip() for v in data['visual_prompts']):
        problems.append('Provide claims and four pairs of visual prompts.')
    if not isinstance(data.get('title'),str) or not data['title'].strip() or len(data['title'])>95:
        problems.append('Use a short title of 95 characters or less.')
    if not data.get('source_evidence'):
        problems.append('Missing source evidence.')
    if reviewed and (not data.get('verified_sources') or
                     any(not link_ok(u) for u in data['verified_sources'])):
        problems.append('Missing or invalid reviewed links.')
    missing = sorted({x['number'] for x in evidence_map(data,reviewed) if not x['url']})
    if missing:
        problems.append('Omit unsupported figures or units: '+', '.join(missing))
    return problems

def validate_file(filename):
    path = Path(filename)
    data = json.loads(path.read_text())
    problems = issues(data)
    data['editorial_issues'] = problems
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2))
    for issue in problems:
        print('Editorial check:', issue)
    return not problems

def describe(data):
    location, era = data.get('historical_location',''), data.get('historical_period','')
    focus = data.get('topic_focus','')
    # The reviewed opening paragraph contains the physical clue, task and setting.
    paragraphs = [' '.join(p.split()) for p in data['narration'].splitlines() if p.strip()]
    if not paragraphs or not content(paragraphs[0]):
        raise ValueError('Description needs reviewed narration')
    intro = paragraphs[0]
    if len(intro.split()) < 12 and len(paragraphs) > 1:
        intro += ' ' + sentences(paragraphs[1])[0]
    lines = [intro,
             f'{location} • {era}'.strip(' •'),
             'AI-generated historical scenes illustrate the story.']
    links = list(dict.fromkeys(u for u in data['verified_sources'] if link_ok(u)))
    if links:
        lines.append('Sources'+'\n'+'\n'.join(links[:5]))
    tag = next((v for k,v in [('egypt','EgyptianHistory'),('rome','AncientRome'),
        ('ireland','IrishHistory'),('titanic','Titanic'),('london','BritishHistory'),
        ('ship','MaritimeHistory'),('jamestown','AmericanHistory')]
        if k in (location+' '+focus).lower()), 'History')
    lines += [f'Follow {BRAND} for more stories from the past.',f'#Shorts #HistoryShorts #{tag} #{BRAND}']
    return '\n\n'.join(filter(None,lines)).replace('<','').replace('>','').replace('**','')

if __name__ == '__main__':
    import sys
    sys.exit(0 if validate_file(sys.argv[1]) else 2)
