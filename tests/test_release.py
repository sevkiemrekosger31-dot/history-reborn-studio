"""Exercise the actual clock and duplicate checks without GitHub or a publication."""
import contextlib
import datetime
import io
import json
import os
import re
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / '.github/workflows'
FLOW = (WORKFLOWS / 'full-auto.yml').read_text()
CHECK = textwrap.dedent(FLOW.split("python3 - <<'PY'\n", 1)[1].split('\n          PY', 1)[0])
CRONS = re.findall("cron: '([^']+)'", FLOW)


class ReleaseTests(unittest.TestCase):
    def allowed(self, cron, delay=0, prior=None, manual=False):
        minute, hour = map(int, cron.split()[:2])
        now = datetime.datetime(2026, 12, 21, hour, minute, tzinfo=datetime.timezone.utc)
        now += datetime.timedelta(minutes=delay)
        run = dict(id=42, workflow_id=1, created_at=now.isoformat(),
                   head_branch='main', event='schedule')
        records = [] if prior is None else [dict(run, id=41)]

        def api(cmd):
            endpoint = cmd[-1].split('/actions/')[1]
            if endpoint == 'runs/42':
                return json.dumps(run)
            if endpoint.startswith('workflows/1/runs?'):
                return json.dumps(dict(workflow_runs=records))
            if endpoint == 'runs/41/jobs':
                return json.dumps(dict(jobs=[dict(name='publish', conclusion=prior)]))
            raise AssertionError(endpoint)

        class Clock(datetime.datetime):
            @classmethod
            def now(cls, tz=None):
                return now

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'decision'
            env = dict(TIMER=cron, GITHUB_RUN_ID='42', GITHUB_REPOSITORY='test/repo',
                       GITHUB_OUTPUT=str(out), GITHUB_STEP_SUMMARY=str(out.with_suffix('.log')),
                       GITHUB_EVENT_NAME='workflow_dispatch' if manual else 'schedule')
            with (patch.dict(os.environ, env), patch('datetime.datetime', Clock),
                  patch('subprocess.check_output', side_effect=api),
                  contextlib.redirect_stdout(io.StringIO()),
                  self.assertRaises(SystemExit) as exit_):
                exec(CHECK, {})
            self.assertEqual(exit_.exception.code, 0)
            return out.read_text().strip() == 'due=true'

    def test_delayed_probes(self):
        self.assertEqual(CRONS, ['7 17 * * *', '22 17 * * *', '52 17 * * *',
                                 '19 0 * * *', '47 3 * * *'])
        for delay in (0, 180, 330):
            self.assertTrue(all(self.allowed(c, delay) for c in CRONS))
        self.assertEqual([self.allowed(c, 389) for c in CRONS[:3]], [True, True, False])
        self.assertFalse(self.allowed(CRONS[2], 368))

    def test_one_production_per_window(self):
        for manual in (False, True):
            self.assertTrue(self.allowed(CRONS[1], prior='skipped', manual=manual))
            for conclusion in ('success', 'failure', 'cancelled', 'in_progress'):
                self.assertFalse(self.allowed(CRONS[1], prior=conclusion, manual=manual))
        self.assertIn('Refuse retries after any upload attempt', FLOW)
        self.assertIn('attempts/$i/jobs', FLOW)

    def test_private_test_public_production(self):
        test = (WORKFLOWS / 'youtube-upload-test.yml').read_text()
        self.assertIn('YOUTUBE_PRIVACY: private', test.split('Upload private video')[1])
        self.assertIn('YOUTUBE_PRIVACY: public', FLOW)
        self.assertIn('next_chunk(num_retries=3)', (ROOT / 'upload_youtube.py').read_text())
