import json, os, sys, time
from pathlib import Path
import anthropic
MODEL=os.getenv('CLAUDE_VERIFY_MODEL','claude-sonnet-5-5')
SCHEMA={'type':'object','properties':{'approved':{'type':'boolean'},'confidence':{'type':'string','enum':['high','medium','low']},'issues':{'type':'array','items':{'type':'string'}},'warnings':{'type':'array','items':{'type':'string'}},'explanation':{'type':'string'}},'required':['approved','confidence','issues','warnings','explanation'],'additionalProperties':False}
def verify_history(filename):
    path=Path(filename); data=json.loads(path.read_text())
    prompt='''Review this historical documentary using your knowledge. Check original topic, dates, places, claims, anachronisms and reconstruction labels. Put ONLY material errors, misleading certainty or topic drift in issues. Put harmless hedged uncertainty in warnings. Approve with high or medium confidence when no blocking issues remain. Never claim independent source verification.\n'''+json.dumps(data,ensure_ascii=False)
    client=anthropic.Anthropic()
    for attempt in range(3):
        try:
            response=client.messages.create(model=MODEL,max_tokens=16000,output_config={'effort':os.getenv('CLAUDE_VERIFY_EFFORT','medium'),'format':{'type':'json_schema','schema':SCHEMA}},messages=[{'role':'user','content':prompt}])
            if response.stop_reason!='end_turn': raise RuntimeError('Incomplete verification')
            result=json.loads(''.join(b.text for b in response.content if b.type=='text'))
            if type(result.get('approved')) is not bool or result.get('confidence') not in ('high','medium','low') or any(not isinstance(result.get(k),list) or not all(isinstance(x,str) for x in result[k]) for k in ('issues','warnings')): raise ValueError('Invalid review')
            break
        except (ValueError,anthropic.RateLimitError,anthropic.APIConnectionError,anthropic.InternalServerError):
            if attempt==2: raise
            time.sleep(2**(attempt+1))
    passed=result['approved'] and result['confidence'] in ('high','medium') and not result['issues']
    status='AUTO_VERIFIED' if passed else 'NEEDS_REVIEW'
    data['automated_validation']=dict(status=status,method='claude_knowledge_review',model=MODEL,historical_facts_independently_verified=False,confidence=result['confidence'],issues=result['issues'],warnings=result['warnings'],explanation=result['explanation'])
    data['status']=status; data['human_fact_checked']=False
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2))
    print(json.dumps(data['automated_validation'],ensure_ascii=False,indent=2))
if __name__=='__main__': verify_history(sys.argv[1])
