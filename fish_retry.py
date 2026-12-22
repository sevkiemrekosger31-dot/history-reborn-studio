"""Bounded transport retries for the existing free Fish Audio voice only."""
import time

import requests


def request_voice(url, **kwargs):
    if kwargs['headers'].get('model') != 's3-pro-free':
        raise ValueError('Only the free voice model is allowed')
    for attempt in range(3):
        wait = 2 ** (attempt + 1)
        try:
            response = requests.post(url, **kwargs)
        except requests.exceptions.SSLError:
            raise
        except requests.ConnectionError:
            if attempt == 2:
                raise RuntimeError('Fish Audio connection unavailable') from None
        else:
            if response.ok:
                return response
            code = response.status_code
            if attempt == 2 or (code != 429 and not 500 <= code < 600):
                raise RuntimeError(f'Fish Audio HTTP {code}')
            retry = response.headers.get('Retry-After', '')
            if retry.isdigit():
                if int(retry) > 60:
                    raise RuntimeError('Fish Audio requested a longer cooldown')
                wait = max(wait, int(retry))
        time.sleep(wait)
