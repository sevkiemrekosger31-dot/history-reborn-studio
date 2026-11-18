import json
import os
import sys
import time
from pathlib import Path

import anthropic

MODEL = os.getenv('CLAUDE_VERIFY_MODEL', 'claude-sonnet-5-5')
MAX_ATTEMPTS = 3


def extract_json(raw):
    raw = raw.strip()
    if raw.startswith('```'):
        raw = raw.split('\n', 1)[-1].rsplit('```', 1)[0].strip()
    result = json.loads(raw)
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

    prompt = f'''You are a careful historical documentary editor.
Review this English YouTube Shorts script using your historical knowledge.
Do not browse websites, download PDFs, or invent sources.
Check historical dates, places, people, events, anachronisms, contradictions,
fictional scenes presented as documented facts, and uncertainty.
Do not claim 100 percent historical certainty or invent citations.
Return ONLY one compact valid JSON object, with no markdown:
{{"approved":false,"confidence":"low","issues":["specific issue"],"explanation":"brief explanation"}}
Set approved to false for material problems or important uncertainty.
Use confidence high, medium, or low. Approve only if confidence is high and issues is empty.
Keep explanation and each issue concise.
TITLE:\n{title}\nNARRATION:\n{narration}\nHISTORICAL CLAIMS:\n{json.dumps(claims, ensure_ascii=False)}'''

    client = anthropic.Anthropic()
    result = None
    errors = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = client.messages.create(
                model=MODEL,
                max_tokens=3000,
                messages=[{'role': 'user', 'content': prompt}],
            )
            raw = ''.join(block.text for block in response.content if block.type == 'text').strip()
            if response.stop_reason == 'max_tokens':
                raise ValueError('Claude response was truncated at max_tokens')
            result = extract_json(raw)
            print(f'Verification response parsed on attempt {attempt}', flush=True)
            break
        except (json.JSONDecodeError, ValueError, anthropic.APIError) as exc:
            errors.append(f'Attempt {attempt}: {type(exc).__name__}: {exc}')
            print(errors[-1], flush=True)
            if attempt < MAX_ATTEMPTS:
                time.sleep(attempt * 2)

    passed = bool(result is not None and result['approved'] is True and result['confidence'] == 'high' and result['issues'] == [])
    if result is None:
        result = {
            'confidence': 'low',
            'issues': ['Automated verification could not be completed.'],
            'explanation': '; '.join(errors)[-1800:],
        }
    data['automated_validation'] = {
        'status': 'AUTO_VERIFIED' if passed else 'NEEDS_REVIEW',
        'method': 'claude_knowledge_review',
        'historical_facts_independently_verified': False,
        'confidence': result['confidence'],
        'issues': result['issues'],
        'explanation': result['explanation'],
    }
    data['status'] = 'AUTO_VERIFIED' if passed else 'NEEDS_REVIEW'
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(data['automated_validation'], ensure_ascii=False, indent=2), flush=True)
    if not passed:
        raise SystemExit(1)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python verify_history.py script.json')
    verify_history(sys.argv[1])
