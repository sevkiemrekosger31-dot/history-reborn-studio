"""Automated evidence-based historical review; NOT a human fact-check."""
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlparse
import requests
import anthropic

API = 'https://en.wikipedia.org/w/api.php'
HEADERS = {'User-Agent': 'HistoryRebornStudio/1.0 (educational documentary source review)'}
MODEL = os.getenv('CLAUDE_VERIFY_MODEL', 'claude-sonnet-5-5')


def wiki_search(query):
    r = requests.get(API, params={'action':'query','list':'search','srsearch':query,
                    'srlimit':5,'format':'json'}, headers=HEADERS, timeout=25)
    r.raise_for_status()
    return [x['title'] for x in r.json()['query']['search']]


def wiki_extract(titles):
    r = requests.get(API, params={'action':'query','prop':'extracts|info',
        'explaintext':1,'exchars':7500,'inprop':'url','redirects':1,
        'titles':'|'.join(titles[:8]),'format':'json'}, headers=HEADERS, timeout=25)
    r.raise_for_status()
    pages = r.json()['query']['pages'].values()
    return [{'title':p.get('title',''), 'url':p.get('fullurl',''),
             'extract':p.get('extract','')[:7500]} for p in pages
             if p.get('extract') and p.get('fullurl')]


def assess(data, pages):
    prompt = """You are an evidence-grounded historical editor. Use ONLY the
provided encyclopedia excerpts as evidence, not your background knowledge.
Approve only if EVERY material claim in the narration is explicitly supported
by the excerpts, and any imagined scene is explicitly labeled as reconstruction.
If the excerpts do not establish a claim, reject it. Do not invent citations.
Return ONLY JSON {"approved":boolean,"issues":[strings],"explanation":string,
"supported_source_urls":[strings]}. The URLs must be from supplied pages.

SCRIPT:
""" + json.dumps({k:data.get(k) for k in ('title','narration','historical_claims','dramatized_details')},ensure_ascii=False) + '\nSOURCES:\n' + json.dumps(pages,ensure_ascii=False)
    client = anthropic.Anthropic()
    res = client.messages.create(model=MODEL,max_tokens=2500,
        messages=[{'role':'user','content':prompt}])
    if res.stop_reason != 'end_turn':
        raise RuntimeError('Incomplete source review')
    raw=''.join(x.text for x in res.content if x.type=='text').strip()
    if raw.startswith('```'):
        raw=raw.split('\n',1)[-1].rsplit('```',1)[0].strip()
    result=json.loads(raw)
    if type(result.get('approved')) is not bool or not isinstance(result.get('issues'),list) or not isinstance(result.get('supported_source_urls'),list):
        raise ValueError('Malformed source review')
    allowed={p['url'] for p in pages}
    urls=result['supported_source_urls']
    if any(url not in allowed for url in urls):
        raise ValueError('Reviewer returned unknown URL')
    passed=result['approved'] and not result['issues'] and bool(urls)
    return passed,result,urls


def review(path):
    file=Path(path)
    data=json.loads(file.read_text(encoding='utf-8'))
    queries = [f"{data.get('historical_location','')} {data.get('topic_focus','')}", str(data.get('title',''))]
    queries += [str(c)[:150] for c in data.get('historical_claims', [])[:3]]
    titles=[]
    for query in queries:
        for title in wiki_search(query)[:3]:
            if title not in titles: titles.append(title)
        if len(titles)>=8: break
    if not titles:
        raise RuntimeError('No source search results')
    pages=wiki_extract(titles)
    if not pages:
        raise RuntimeError('No accessible source excerpts')
    passed,result,urls=assess(data,pages)
    data['verified_sources']=urls if passed else []
    data['auto_verification']={
        'status':'AUTO_SOURCE_SUPPORTED' if passed else 'NEEDS_REVIEW',
        'method':'wikipedia_excerpts_and_claude_review',
        'human_verified':False,
        'issues':result['issues'],
        'explanation':result.get('explanation',''),
        'candidate_source_urls':[p['url'] for p in pages]
    }
    data['human_fact_checked']=False
    file.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(data['auto_verification'],ensure_ascii=False,indent=2))
    return passed

if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit('Usage: source_review.py script.json')
    sys.exit(0 if review(sys.argv[1]) else 2)
