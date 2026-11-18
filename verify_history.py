import json
import os
import sys
import time
from pathlib import Path

import anthropic

MODEL = os.getenv('CLAUDE_VERIFY_MODEL', 'claude-sonnet-5-5')
EFFORT = os.getenv('CLAUDE_VERIFY_EFFORT', 'medium')
MAX_ATTEMPTS = 3

SCHEMA = {
    'type': 'object',
    'properties': {
        'approved': {'type': 'boolean'},
        'confidence': {'type': 'string', 'enum': ['high', 'medium', 'low']},
        'issues': {'type': 'array', 'items': {'type': 'string'}},
        'explanation': {'type': 'string'},
    },
    'required': ['approved', 'confidence', 'issues', 'explanation'],
    'additionalProperties': False,
}

# Errors worth retrying. Auth (401), bad request (400) and refusals are not.
RETRYABLE = (
    json.JSONDecodeError,
    ValueError,
    anthropic.RateLimitError,
    anthropic.APIConnectionError,
    anthropic.InternalServerError,
)


class RefusalError(RuntimeError):
    pass


def validate_result(result):
    if not isinstance(result, dict):
        raise ValueError('Verification response must be a JSON object')
    if type(result.get('approved')) is not bool:
        raise ValueError('approved must be a boolean')
    if result.get('confidence') not in ('high', 'medium', 'low'):
        raise ValueError('confidence must be high, medium, or low')
    if not isinstance(result.get('issues'), list) or not all(isinstance(x, str) for x in result['issues']):
        raise ValueError('issues must be a list of strings')
    if not isinstance(result.get('explanation'), str):
        raise ValueError('explanation must be a string')
    return result


def build_prompt(title, narration, claims):
    return f'''You are a careful historical documentary editor.
Review this English YouTube Shorts script using your historical knowledge.
Do not invent sources or citations.
Check historical dates, places, people, events, anachronisms, contradictions,
fictional scenes presented as documented facts, and uncertainty.
Do not claim 100 percent historical certainty.
Reject material factual errors, fabricated quotations, anachronisms and misleading certainty.
Clearly labelled imagined reconstruction is allowed. Minor uncertainty is allowed when hedged.
Use confidence high, medium, or low. Approve with high or medium confidence only when no material issues remain.
Keep explanation and each issue concise.

TITLE:
{title}

NARRATION:
{narration}

HISTORICAL CLAIMS:
{json.dumps(claims, ensure_ascii=False)}'''


def ask_claude(client, prompt):
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={
            'effort': EFFORT,
            'format': {'type': 'json_schema', 'schema': SCHEMA},
        },
        messages=[{'role': 'user', 'content': prompt}],
    )
    if response.stop_reason == 'refusal':
        raise RefusalError('Claude declined to review this script')
    if response.stop_reason == 'max_tokens':
        raise ValueError('Claude response was truncated at max_tokens')
    raw = ''.join(block.text for block in response.content if block.type == 'text').strip()
    return validate_result(json.loads(raw))


def verify_history(file_path):
    path = Path(file_path)
    data = json.loads(path.read_text(encoding='utf-8'))
    title = data.get('title', '')
    narration = data.get('narration', '')
    claims = data.get('historical_claims', [])
    if not isinstance(title, str) or not title.strip() or not isinstance(narration, str) or not narration.strip():
        raise ValueError('Title or narration is missing')
    if not isinstance(claims, list) or not claims:
        raise ValueError('Historical claims are missing')

    prompt = build_prompt(title, narration, claims)
    client = anthropic.Anthropic()  # SDK already retries transient errors twice
    result = None
    errors = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            result = ask_claude(client, prompt)
            print(f'Verification response parsed on attempt {attempt}', flush=True)
            break
        except RETRYABLE as exc:
            errors.append(f'Attempt {attempt}: {type(exc).__name__}: {exc}')
            print(errors[-1], flush=True)
            if attempt < MAX_ATTEMPTS:
                time.sleep(attempt * 2)
        except (RefusalError, anthropic.APIStatusError) as exc:
            # Not retryable: refusal, invalid key, bad request, etc.
            errors.append(f'Attempt {attempt}: {type(exc).__name__}: {exc}')
            print(errors[-1], flush=True)
            break

    passed = bool(
        result is not None
        and result['approved'] is True
        and result['confidence'] in ('high', 'medium')
        and result['issues'] == []
    )
    completed = result is not None
    if not completed:
        result = {
            'confidence': 'low',
            'issues': ['Automated verification could not be completed.'],
            'explanation': '; '.join(errors)[-1800:],
        }
    data['automated_validation'] = {
        'status': 'AUTO_VERIFIED' if passed else 'NEEDS_REVIEW',
        'method': 'claude_knowledge_review',
        'model': MODEL,
        'historical_facts_independently_verified': False,
        'confidence': result['confidence'],
        'issues': result['issues'],
        'explanation': result['explanation'],
    }
    data['status'] = 'AUTO_VERIFIED' if passed else 'NEEDS_REVIEW'
    # Automated review never replaces the human fact-check gate.
    data.setdefault('human_fact_checked', False)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(data['automated_validation'], ensure_ascii=False, indent=2), flush=True)
    # Exit 1 only when the review itself could not run (API error, refusal, bad output).
    # NEEDS_REVIEW is a normal outcome: it is recorded in the JSON, not as a failed step.
    if not completed:
        raise SystemExit(1)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python verify_history.py script.json')
    verify_history(sys.argv[1])
