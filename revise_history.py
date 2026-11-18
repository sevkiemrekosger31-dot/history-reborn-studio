import json, os, re, sys
from pathlib import Path
import anthropic
from source_review import wiki_search, wiki_extract

def revise(filename):
    path=Path(filename)
    data=json.loads(path.read_text(encoding='utf-8'))
    issues=data.get('automated_validation',{}).get('issues',[])+data.get('auto_verification',{}).get('issues',[])
    queries=[str(data.get('title','')), f"{data.get('historical_location','')} {data.get('topic_focus','')}"]
    queries += [str(c)[:150] for c in data.get('historical_claims',[])[:3]]
    titles=[]
    for query in queries:
        for title in wiki_search(query)[:3]:
            if title not in titles: titles.append(title)
        if len(titles)>=8: break
    pages=wiki_extract(titles)
    if not pages: raise RuntimeError('No source excerpts for revision')
    instructions=("Rewrite this historical documentary narration using ONLY facts explicitly supported by the provided excerpts. "
      "Remove unsupported facts; never invent a replacement. Clearly label illustrative reconstruction. "
      "Resolve reviewer issues. Produce 120-190 narration words and exactly eight visual prompts. "
      "Return ONLY valid JSON with title, narration, historical_claims (list), dramatized_details (list), "
      "visual_prompts (list), disclaimer. No invented sources or quotations. ")
    prompt=instructions+'\nISSUES:\n'+json.dumps(issues,ensure_ascii=False)+'\nSCRIPT:\n'+json.dumps(data,ensure_ascii=False)+'\nEVIDENCE:\n'+json.dumps(pages,ensure_ascii=False)
    response=anthropic.Anthropic().messages.create(model=os.getenv('ANTHROPIC_MODEL','claude-sonnet-5-5'),max_tokens=6500,messages=[{'role':'user','content':prompt}])
    if response.stop_reason!='end_turn': raise RuntimeError('Incomplete revision')
    raw=''.join(x.text for x in response.content if x.type=='text').strip()
    raw=re.sub(r'^```(?:json)?\s*|\s*```$','',raw)
    result=json.loads(raw)
    required=('title','narration','historical_claims','dramatized_details','visual_prompts','disclaimer')
    if any(k not in result for k in required): raise ValueError('Incomplete revision fields')
    if not 120<=len(result['narration'].split())<=190 or len(result['visual_prompts'])!=8: raise ValueError('Invalid revision length')
    for k in required: data[k]=result[k]
    data['status']='PENDING_FACT_CHECK';data['verified_sources']=[];data['human_fact_checked']=False
    data.pop('automated_validation',None);data.pop('auto_verification',None)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Revision ready for re-verification')
if __name__=='__main__': revise(sys.argv[1])
