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

def estimated_total():
    rows = json.loads(FILE.read_text()) if FILE.is_file() else []
    return sum(r['estimated_usd'] or 0 for r in rows)

class BudgetStop(RuntimeError):
    """Decline optional work before it uses the next checks' allowance."""


# USD planning amounts per operation, based on recent usage receipts.
# A draft, a rewrite and a review have very different output sizes.
_REVIEW = .021 + .035  # historical check, then source comparison
_PLAN = {
    'refill': .065 + .064 + _REVIEW + .009,
    'draft': .064 + _REVIEW + .009,  # includes search planning
    'revision': .080 + _REVIEW + .009,
    'history': _REVIEW + .009,
    'sources': .035 + .009,
    'text': .021 + .009,
    'voice': .009, 'whisper': .009, 'image': 0,
}


def budget_check(stage, remaining=4):
    """Reserve the remaining path to a finished film. Amounts are estimates."""
    import math
    limit = float(os.environ.get('HISTORY_MAX_ESTIMATE_USD') or '0.40')
    if not math.isfinite(limit) or limit <= 0:
        raise RuntimeError('Invalid estimated run budget')
    # Recent 1024x1536 medium receipts are ~0.035 each. Leave room for input.
    reserve = remaining * .036 + _PLAN[stage]
    spent = estimated_total()
    if spent + reserve > limit + 1e-12:
        raise BudgetStop(f'Estimate before {stage}: USD {spent:.5f} used + '
                         f'{reserve:.3f} reserved exceeds {limit:.3f}.')


def can_finish(stage):
    try:
        budget_check(stage)
    except BudgetStop as exc:
        print(exc, flush=True)
        return False
    return True
