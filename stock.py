"""The shelf: which Short or film airs next. Needs no key and no library.

    python stock.py            # how much is left, for people and for the task that refills it
"""
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
RECORDS = ROOT / 'records'
SHORTS_A_DAY = 2
# One long film every three days, at 3 pm New York: between the two Shorts.
TZ, HOUR, LAST_HOUR, EVERY = ZoneInfo('America/New_York'), 15, 22, 3
FIRST = date(2026, 12, 28)


def queue(kind):
    return json.loads((ROOT / kind / 'queue.json').read_text(encoding='utf-8'))


def records():
    out = []
    for path in sorted(RECORDS.glob('*.json')):
        row = json.loads(path.read_text(encoding='utf-8'))
        if row.get('episode'):
            out.append(row)
    return out


def aired(kind):
    return [r['episode'] for r in records() if r.get('kind') == kind]


def waiting(kind):
    seen = set(aired(kind))
    return [name for name in queue(kind) if name not in seen]


def key(title):
    return ''.join(c for c in title.casefold() if c.isalnum())


def choose(kind, titles_of, uploaded=()):
    """The next episode that is neither in our records nor, by its title, already on the channel."""
    there = {key(t) for t in uploaded}
    for name in waiting(kind):
        if key(titles_of(name)) not in there:
            return name
        print(f'::warning::{name} is already on the channel, skipping it')
    return ''


def film_due(rows, now):
    """(day, reason). day is '' when no film should be made now."""
    local = now.astimezone(TZ)
    days = [date.fromisoformat(r['day']) for r in rows if r.get('kind') == 'films' and r.get('day')]
    due = max(days) + timedelta(days=EVERY) if days else FIRST
    if local.date() < due:
        return '', f'Next film is due on {due}'
    if local.hour >= LAST_HOUR:
        return '', 'Too late today, trying again tomorrow'
    return str(local.date()), 'Due'


def film_plan(day, now):
    """Upload early as private with a publish time, or publish at once when the hour has passed."""
    at = datetime.combine(date.fromisoformat(day), datetime.min.time(), TZ).replace(hour=HOUR)
    if now.astimezone(TZ).date() != at.date():
        raise RuntimeError('This film belongs to another day. Nothing uploaded.')
    if now >= at - timedelta(minutes=20):
        return dict(privacyStatus='public')
    return dict(privacyStatus='private', publishAt=at.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))


def output(**values):
    for k, v in values.items():
        print(f'{k}={v}')
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
            print(*(f'{k}={v}' for k, v in values.items()), sep='\n', file=f)


def main():
    shorts, films = waiting('shorts'), waiting('films')
    if sys.argv[1:] == ['film-due']:
        day, why = film_due(records(), datetime.now(timezone.utc))
        name = films[0] if day and films else ''
        if day and not films:
            print('::warning::A film is due, but the shelf is empty')
        print(why)
        output(film=name, day=day if name else '')
        return
    print(f'Shorts waiting: {len(shorts)} ({len(shorts) / SHORTS_A_DAY:.1f} days): ' + ', '.join(shorts))
    print(f'Films waiting: {len(films)} ({len(films) * EVERY} days): ' + ', '.join(films))
    if len(shorts) < 6 * SHORTS_A_DAY:
        print('::warning::Fewer than 6 days of Shorts on the shelf')
    if len(films) < 2:
        print('::warning::Fewer than 2 films on the shelf')


if __name__ == '__main__':
    main()
