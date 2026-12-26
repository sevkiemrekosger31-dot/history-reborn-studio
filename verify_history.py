from usage_history import record, budget_check, text_limit
import json, os, sys, time
from pathlib import Path
import anthropic
MODEL=os.getenv('CLAUDE_VERIFY_MODEL','claude-sonnet-5-5')
SCHEMA={'type':'object','properties':{'approved':{'type':'boolean'},'confidence':{'type':'string','enum':['high','medium','low']},'issues':{'type':'array','items':{'type':'string'}},'warnings':{'type':'array','items':{'type':'string'}},'explanation':{'type':'string'}},'required':['approved','confidence','issues','warnings','explanation'],'additionalProperties':False}
EFFORT = os.getenv('CLAUDE_VERIFY_EFFORT', 'medium')
MAX_ATTEMPTS = 2
RETRYABLE = (ValueError, anthropic.RateLimitError, anthropic.APIConnectionError, anthropic.InternalServerError)

class RefusalError(RuntimeError):
    pass


def validate_result(result):
    if not isinstance(result, dict) or type(result.get('approved')) is not bool:
        raise ValueError('Invalid approval')
    if result.get('confidence') not in ('high', 'medium', 'low'):
        raise ValueError('Invalid confidence')
    for key in ('issues', 'warnings'):
        if not isinstance(result.get(key), list) or not all(isinstance(x, str) for x in result[key]):
            raise ValueError('Invalid ' + key)
    if not isinstance(result.get('explanation'), str):
        raise ValueError('Invalid explanation')
    return result


def build_prompt(title, narration, claims, topic=None):
    return """You are a careful historical documentary editor. Review using historical knowledge.
Check dates, places, people, events, anachronisms, contradictions, invented quotations,
misleading certainty and fidelity to the original topic. Visual dramatizations are separately labeled in the description. Do not require spoken production directions.
Put only material problems in issues; put harmless hedged uncertainty in warnings.
Approve with high or medium confidence only when no material issues remain.
Do not invent sources or claim independent verification.
""" + json.dumps(dict(title=title, narration=narration, historical_claims=claims, original_topic=topic), ensure_ascii=False)


def ask_claude(client, prompt):
    budget_check("history")
    response = client.messages.create(
        model=MODEL, max_tokens=text_limit(
            MODEL, prompt + json.dumps(SCHEMA), 'sources', 16000, 1000),
        output_config={'effort': EFFORT, 'format': {'type': 'json_schema', 'schema': SCHEMA}},
        messages=[{'role': 'user', 'content': prompt}],
    )
    record('Anthropic',MODEL,response.usage)
    if response.stop_reason == 'refusal':
        raise RefusalError('Claude declined review')
    if response.stop_reason != 'end_turn':
        raise ValueError('Incomplete review')
    raw = ''.join(b.text for b in response.content if b.type == 'text').strip()
    return validate_result(json.loads(raw))


def verify_history(file_path):
    path = Path(file_path)
    data = json.loads(path.read_text(encoding='utf-8'))
    title, narration, claims = (data.get(k) for k in ('title', 'narration', 'historical_claims'))
    if not isinstance(title, str) or not title.strip() or not isinstance(narration, str) or not narration.strip():
        raise ValueError('Title or narration missing')
    if not isinstance(claims, list) or not claims:
        raise ValueError('Historical claims missing')
    topic = {k: data.get(k) for k in ('historical_location', 'historical_period', 'topic_focus')}
    prompt = build_prompt(title, narration, claims, topic)
    client = anthropic.Anthropic(max_retries=0)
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
            errors.append(f'Attempt {attempt}: {type(exc).__name__}: {exc}')
            print(errors[-1], flush=True)
            break
    completed = result is not None
    passed = bool(completed and result['approved'] and result['confidence'] in ('high', 'medium') and not result['issues'])
    if not completed:
        result = dict(confidence='low', issues=['Automated verification could not be completed.'], warnings=[], explanation='; '.join(errors)[-1800:])
    status = 'AUTO_VERIFIED' if passed else 'NEEDS_REVIEW'
    data['automated_validation'] = dict(status=status, method='claude_knowledge_review', model=MODEL,
        historical_facts_independently_verified=False, confidence=result['confidence'], issues=result['issues'],
        warnings=result['warnings'], explanation=result['explanation'])
    data['status'] = status
    data['human_fact_checked'] = False
    data['verified_sources'] = []
    data.pop('auto_verification', None)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(data['automated_validation'], ensure_ascii=False, indent=2), flush=True)
    if not completed:
        raise SystemExit(1)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python verify_history.py script.json')
    verify_history(sys.argv[1])

