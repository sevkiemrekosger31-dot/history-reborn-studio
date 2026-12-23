"""One release key per target hour. UTC instants are compared across DST boundaries."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
from zoneinfo import ZoneInfo

UTC = timezone.utc
TZ = ZoneInfo('UTC')
# Each independent check is bound to exactly one release. A delayed check cannot
# migrate into the next slot. Only the lead checks may stage a private video.
PROBES = {'7 11 * * *': (17, True),
 '22 14 * * *': (17, True),
 '7 17 * * *': (17, False),
 '47 18 * * *': (0, True),
 '3 21 * * *': (0, True),
 '19 0 * * *': (0, False)}
HOURS = sorted({hour for hour, lead in PROBES.values()})
JOB = 'publish'


def parse(stamp):
    result = datetime.fromisoformat(stamp.replace('Z', '+00:00'))
    if result.tzinfo is None:
        raise ValueError('Expected timezone')
    return result.astimezone(UTC)


def target(key):
    local = datetime.strptime(key, '%Y-%m-%d-%H').replace(tzinfo=TZ)
    if local.hour not in HOURS or local.strftime('%Y-%m-%d-%H') != key:
        raise ValueError('Invalid release key')
    return local.astimezone(UTC)


def current(instant):
    local = instant.astimezone(TZ)
    day = local.date()
    if local.hour < HOURS[0]:
        day -= timedelta(days=1)
    hour = HOURS[0] if HOURS[0] <= local.hour < HOURS[1] else HOURS[1]
    return f'{day}-{hour:02d}'


def choose(cron, created, now):
    if cron not in PROBES or created > now + timedelta(minutes=1):
        return None
    hour, lead = PROBES[cron]
    key = current(created)
    if int(key[-2:]) != hour:
        if not lead:
            return None
        day = created.astimezone(TZ).date()
        key = f'{day}-{hour:02d}'
        if target(key) <= created:
            key = f'{day + timedelta(days=1)}-{hour:02d}'
        if target(key) - created > timedelta(hours=7):
            return None
    due = target(key)
    if now >= due and current(now) != key:
        return None
    if now < due and not lead:
        return None
    return key


def delivery(privacy, now=None):
    """Called immediately before insert, after rendering and all checks."""
    key = os.getenv('PLANNED_RELEASE', '')
    if not key or privacy != 'public':
        return {'privacyStatus': privacy}
    now = now or datetime.now(UTC)
    if key == 'manual-20261223-2056':
        # Separate, time-limited receipt for this single viewer-requested extra.
        if not (os.getenv('GITHUB_EVENT_NAME') == 'push'
                and os.getenv('GITHUB_WORKFLOW_REF') == 'sevkiemrekosger31-dot/history-reborn-studio/.github/workflows/extra-20261223-2056.yml@refs/heads/main'
                and os.getenv('GITHUB_RUN_ATTEMPT') == '1'
                and os.getenv('GITHUB_REF') == 'refs/heads/main'
                and parse('2026-12-23T20:56:00Z') <= now < parse('2026-12-23T22:00:00Z')):
            raise RuntimeError('Invalid or expired one-time publication')
        return {'privacyStatus': 'public'}
    due = target(key)
    if now >= due:
        if current(now) != key:
            raise RuntimeError('Expired release. No YouTube request sent.')
        return {'privacyStatus': 'public'}
    if os.getenv('GITHUB_EVENT_NAME') != 'schedule' or due - now > timedelta(hours=7):
        raise RuntimeError('Early upload requires an authorized schedule')
    return {'privacyStatus': 'private', 'publishAt': due.strftime('%Y-%m-%dT%H:%M:%SZ')}


def verified(plan, actual, now=None):
    """Never treat an ordinary private upload as a confirmed scheduled release."""
    if actual.get('uploadStatus') in ('failed', 'rejected', 'deleted'):
        return False
    when = plan.get('publishAt')
    if not when:
        return actual.get('privacyStatus') == plan['privacyStatus']
    if actual.get('privacyStatus') == 'public':
        return (now or datetime.now(UTC)) >= parse(when)
    try:
        return actual.get('privacyStatus') == 'private' and parse(actual['publishAt']) == parse(when)
    except (KeyError, TypeError, AttributeError, ValueError):
        return False


def api(path):
    base = 'repos/' + os.environ['GITHUB_REPOSITORY'] + '/actions/'
    return json.loads(subprocess.check_output(['gh', 'api', base + path]))


def previous(run, key):
    # Job names carry the intended release, even if the runner started a day
    # earlier. Also recognize pre-migration jobs by their original window.
    page = api(f"workflows/{run['workflow_id']}/runs?branch=main&per_page=100")['workflow_runs']
    earliest = target(key) - timedelta(hours=7)
    for other in page:
        if (other['id'] == run['id'] or other['workflow_id'] != run['workflow_id']
                or other['head_branch'] != 'main' or other['event'] not in ('schedule','workflow_dispatch')
                or parse(other['created_at']) < earliest):
            continue
        for job in api(f"runs/{other['id']}/jobs")['jobs']:
            if job['conclusion'] == 'skipped':
                continue
            if (job['name'] == JOB + ' / ' + key or
                    (job['name'] == JOB and current(parse(other['created_at'])) == key)):
                return other['id']
    if len(page) == 100 and all(parse(r['created_at']) >= earliest for r in page):
        raise RuntimeError('Incomplete release history. Stop before production.')
    return None


def decide(env, now):
    event = env['GITHUB_EVENT_NAME']
    run = api('runs/' + env['GITHUB_RUN_ID'])
    created = parse(run['created_at'])
    if event == 'schedule':
        key = choose(env['SCHEDULE'], created, now)
    elif event == 'workflow_dispatch' and current(created) == current(now):
        key = current(now)
    else:
        key = None
    if not key:
        return False, '', 'Expired or unconfirmed release'
    prior = previous(run, key)
    if prior:
        return False, key, f'Already attempted by {prior}'
    return True, key, 'Target UTC ' + target(key).isoformat()


def preflight(now=None):
    """A retry of the publish job can bypass the original window job."""
    key = os.environ['PLANNED_RELEASE']
    if key != 'manual-20261223-2056':
        target(key)  # Validate regular release keys before checking receipts.
    delivery('public', now)
    for path in Path('records').glob('*.json'):
        receipt = json.loads(path.read_text()).get('publication') or {}
        if receipt.get('slot') == key and receipt.get('id'):
            raise RuntimeError('Existing upload receipt for ' + key + '. Check YouTube before retrying.')


def main():
    ok, key, reason = decide(os.environ, datetime.now(UTC))
    result = ('Continue' if ok else 'Skip') + ' ' + key + ' ' + reason
    print(result)
    with Path(os.environ['GITHUB_OUTPUT']).open('a') as out:
        print('proceed=' + str(ok).lower(), 'slot=' + key, sep='\n', file=out)
    with Path(os.environ['GITHUB_STEP_SUMMARY']).open('a') as out:
        print(result, file=out)


if __name__ == '__main__':
    main()
