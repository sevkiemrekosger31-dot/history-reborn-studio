"""Provider-reported counts only. Estimates exclude tax, retries without receipts and runner costs."""
import json, math, os
from pathlib import Path
FILE=Path('output/api_usage.json')
TEXT_MODEL = 'claude-sonnet-5-5'
INPUT_MICROS, OUTPUT_MICROS = 2, 10

def record(provider, model, usage=None, seconds=0):
    def get(obj,key):
        return int((obj.get(key) if isinstance(obj,dict) else getattr(obj,key,None)) or 0)
    inp,out=get(usage,'input_tokens'),get(usage,'output_tokens')
    amount=None
    if model == TEXT_MODEL and (inp or out):
        amount=(inp*INPUT_MICROS+out*OUTPUT_MICROS)/1e6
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


def _balance():
    limit = float(os.environ.get('HISTORY_MAX_ESTIMATE_USD') or '0.40')
    if not math.isfinite(limit) or limit <= 0:
        raise RuntimeError('Invalid estimated run budget')
    rows = json.loads(FILE.read_text()) if FILE.is_file() else []
    costs = [row.get('estimated_usd') for row in rows]
    if any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in costs):
        raise RuntimeError('Unpriced or invalid usage. Stop before spending again.')
    return limit, sum(costs)


def budget_check(stage, remaining=4):
    """Reserve the remaining path to a finished film. Return the spare USD."""
    limit, spent = _balance()
    # Recent 1024x1536 medium receipts are ~0.035 each. Leave room for input.
    reserve = remaining * .036 + _PLAN[stage]
    if spent + reserve > limit + 1e-12:
        raise BudgetStop(f'Estimate before {stage}: USD {spent:.5f} used + '
                         f'{reserve:.3f} reserved exceeds {limit:.3f}.')
    return limit - spent - reserve


def text_limit(model, prompt, following, maximum, minimum):
    """Constrain one request while leaving all downstream estimates intact.

    Use prompt bytes as a conservative token estimate, plus framing headroom.
    The ledger still charges provider-reported counts, including incomplete replies.
    """
    if model != TEXT_MODEL:
        raise RuntimeError('No text estimate for this model')
    spare = budget_check(following)
    input_allowance = (len(prompt.encode('utf-8')) + 1024) * INPUT_MICROS
    available = (math.floor(spare * 1e6 + 1e-6) - input_allowance) // OUTPUT_MICROS
    if available < minimum:
        raise BudgetStop(f'Insufficient text allowance before {following}. '
                         f'Need at least {minimum} output tokens after input.')
    return min(maximum, available)


def can_finish(stage):
    try:
        budget_check(stage)
    except BudgetStop as exc:
        print(exc, flush=True)
        return False
    return True
