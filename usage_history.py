"""Provider-reported counts only. Estimates exclude tax, retries without receipts and runner costs."""
import json, os
from pathlib import Path
FILE=Path('output/api_usage.json')

def record(provider, model, usage=None, seconds=0):
    def get(obj,key):
        return int((obj.get(key) if isinstance(obj,dict) else getattr(obj,key,None)) or 0)
    inp,out=get(usage,'input_tokens'),get(usage,'output_tokens')
    amount=None
    if model=='claude-sonnet-5-5' and (inp or out):
        amount=(inp*2+out*10)/1e6
    elif model=='gpt-image-2.6-flare' and (inp or out):
        amount=(inp*5+out*30)/1e6
    elif model=='whisper-1':
        amount=seconds*.006/60
    elif model=='s3-pro-free':
        amount=0
    rows=json.loads(FILE.read_text()) if FILE.exists() else []
    rows.append(dict(provider=provider,model=model,input_tokens=inp,output_tokens=out,
                     audio_seconds=seconds,estimated_usd=amount))
    FILE.parent.mkdir(exist_ok=True)
    FILE.write_text(json.dumps(rows,indent=2))
    total=sum(r['estimated_usd'] or 0 for r in rows)
    missing=sum(r['estimated_usd'] is None for r in rows)
    print(f'API estimate so far: USD {total:.5f} (unpriced responses: {missing})',flush=True)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            f.write(f'- {model} · {inp} in / {out} out · cumulative estimate USD {total:.5f} · {missing} unpriced\n')
