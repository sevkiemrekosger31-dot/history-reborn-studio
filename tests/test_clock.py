"""Run offline with python -m unittest discover -s tests."""
from datetime import datetime, timedelta
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
import os
import re

import release_clock as c


class ReleaseClock(TestCase):
    def test_all_probes_and_seasons(self):
        source = (Path(__file__).resolve().parents[1] / '.github/workflows/full-auto.yml').read_text()
        self.assertEqual(re.findall("cron: '([^']+)'", source), list(c.PROBES))
        self.assertIn('PLANNED_RELEASE: ${{ needs.window.outputs.slot }}', source)
        for date in ('2026-07-04', '2026-12-24', '2027-03-14', '2027-11-07'):
            for hour in range(24):
                t = datetime.fromisoformat(date).replace(tzinfo=c.TZ, hour=hour, minute=20).astimezone(c.UTC)
                keys = c.upcoming(t)
                self.assertEqual(keys, sorted(set(keys)))
                self.assertEqual(keys[0], c.current(t))
                self.assertIn(len(keys), (3, 4))          # the open release and at least a full day after it
                self.assertTrue(all(t < c.target(k) <= t + c.LEAD for k in keys[1:]))
                for done, key in enumerate(keys):
                    for cron in c.PROBES:
                        self.assertEqual(c.choose(cron, t, t, keys[:done].__contains__), key)
                    with patch.dict(os.environ, PLANNED_RELEASE=key, GITHUB_EVENT_NAME='schedule'):
                        plan = c.delivery('public', t)
                        if done:
                            self.assertEqual(plan['privacyStatus'], 'private')
                            self.assertEqual(c.parse(plan['publishAt']), c.target(key))
                            self.assertFalse(c.verified(plan, {'privacyStatus': 'private'}, t))
                            self.assertFalse(c.verified(plan, {'privacyStatus': 'public'}, t))
                            self.assertFalse(c.verified(plan, dict(plan, publishAt='2026-01-01T00:00:00Z'), t))
                        else:
                            self.assertEqual(plan, {'privacyStatus': 'public'})
                        self.assertTrue(c.verified(plan, plan, t))
                        self.assertFalse(c.verified(plan, dict(plan, uploadStatus='rejected'), t))
                        self.assertEqual(c.delivery('private', t), {'privacyStatus': 'private'})
                self.assertIsNone(c.choose(c.PROBES[0], t, t, keys.__contains__))
                self.assertIsNone(c.choose(c.PROBES[0], t, t + timedelta(days=1)))

    def test_github_sleeps(self):
        """The real start times of 22 to 28 December 2026. Every release must be on the channel before its hour."""
        starts = ['2026-12-22T02:25', '2026-12-22T06:47', '2026-12-22T10:47', '2026-12-22T21:53', '2026-12-22T22:11',
                  '2026-12-22T22:31', '2026-12-23T06:06', '2026-12-23T10:54', '2026-12-23T21:54', '2026-12-24T01:16',
                  '2026-12-24T06:13', '2026-12-24T17:38', '2026-12-24T20:02', '2026-12-24T21:57', '2026-12-24T23:15',
                  '2026-12-25T01:11', '2026-12-25T06:10', '2026-12-25T17:37', '2026-12-25T19:56', '2026-12-25T21:55',
                  '2026-12-25T23:12', '2026-12-26T00:59', '2026-12-26T05:59', '2026-12-26T16:49', '2026-12-26T18:56',
                  '2026-12-26T20:48', '2026-12-26T22:26', '2026-12-27T00:29', '2026-12-27T05:51', '2026-12-27T17:20',
                  '2026-12-27T18:57', '2026-12-27T21:24', '2026-12-27T22:39', '2026-12-28T00:50', '2026-12-28T06:45']
        sent = {}
        for start in starts:
            t = datetime.fromisoformat(start).replace(tzinfo=c.UTC)
            key = c.choose(c.PROBES[0], t, t, sent.__contains__)
            if key:
                sent[key] = t
        due = [k for k in sent if '2026-12-23-00' <= k <= '2026-12-29-00']
        self.assertEqual(len(due), 13)                    # two a day, none missing
        self.assertTrue(all(sent[k] < c.target(k) for k in due), sent)

    def test_manual_and_expired(self):
        key='2026-12-24-%02d' % c.HOURS[0]
        t=c.target(key)
        with patch.dict(os.environ,PLANNED_RELEASE=key,GITHUB_EVENT_NAME='workflow_dispatch'):
            with self.assertRaises(RuntimeError):
                c.delivery('public',t-timedelta(minutes=1))
            with self.assertRaises(RuntimeError):
                c.delivery('public',t+timedelta(days=1))
        self.assertIsNone(c.choose('unknown',t,t))

    def test_duplicate_or_unconfirmed_production(self):
        if not hasattr(c, 'previous'):
            return  # This channel has an existing transactional upload ledger.
        key='2026-12-24-%02d' % c.HOURS[0]
        run=dict(id=51,workflow_id=12)
        record=dict(run,id=49,head_branch='main',event='schedule',
                    created_at=(c.target(key)-timedelta(hours=4)).isoformat())
        for status in ('skipped', 'success','failure','cancelled',None):
            job=dict(name=c.JOB+' / '+key,conclusion=status)
            with patch.object(c,'api',side_effect=[dict(workflow_runs=[record]),dict(jobs=[job])]):
                self.assertEqual(c.previous(run,key),None if status=='skipped' else 49)
