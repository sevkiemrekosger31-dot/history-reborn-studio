"""Exercise the actual clock and duplicate checks without GitHub or a publication."""
from datetime import datetime, timedelta, timezone
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import release_clock as clock

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / '.github/workflows'
FLOW = (WORKFLOWS / 'full-auto.yml').read_text()
CRONS = re.findall("cron: '([^']+)'", FLOW)


class ReleaseTests(unittest.TestCase):
    def allowed(self, cron, delay=0, prior=None, manual=False, wait=0, legacy=False):
        minute, hour = map(int, cron.split()[:2])
        now = datetime(2026, 12, 21, hour, minute, tzinfo=timezone.utc) + timedelta(minutes=delay)
        event = 'workflow_dispatch' if manual else 'schedule'
        run = dict(id=42, workflow_id=1, created_at=now.isoformat(),
                   head_branch='main', event=event)
        records = [] if prior is None else [dict(run, id=41)]
        slot = clock.current(now) if manual else clock.choose(cron, now, now)
        name = 'publish' if legacy else f'publish / {slot}'

        def api(endpoint):
            if endpoint == 'runs/42':
                return run
            if endpoint.startswith('workflows/1/runs?'):
                return dict(workflow_runs=records)
            if endpoint == 'runs/41/jobs':
                return dict(jobs=[dict(name=name, conclusion=prior)])
            raise AssertionError(endpoint)

        env = dict(SCHEDULE=cron, GITHUB_RUN_ID='42', GITHUB_EVENT_NAME=event)
        with patch.object(clock,'api',side_effect=api):
            return clock.decide(env, now + timedelta(minutes=wait))

    def test_delayed_probes(self):
        self.assertEqual(CRONS, ['7 11 * * *', '22 14 * * *', '7 17 * * *',
                                 '47 18 * * *', '3 21 * * *', '19 0 * * *'])
        for delay in (0, 180, 330):
            self.assertTrue(all(self.allowed(c, delay)[0] for c in CRONS))
        self.assertEqual(self.allowed(CRONS[3])[1], '2026-12-22-00')
        self.assertEqual(self.allowed(CRONS[3],manual=True)[1], '2026-12-21-17')
        self.assertTrue(self.allowed(CRONS[2], 412)[0])
        self.assertFalse(self.allowed(CRONS[2], 413)[0])
        for manual in (True,False):
            self.assertFalse(self.allowed(CRONS[2], manual=manual, wait=413)[0])

    def test_one_production_per_window(self):
        for manual in (False, True):
            for legacy in (False,True):
                self.assertTrue(self.allowed(CRONS[2], prior='skipped', manual=manual, legacy=legacy)[0])
                for conclusion in ('success', 'failure', 'cancelled', 'in_progress'):
                    self.assertFalse(self.allowed(CRONS[2], prior=conclusion, manual=manual, legacy=legacy)[0])
        self.assertFalse(self.allowed(CRONS[0], prior='success')[0])
        self.assertTrue(self.allowed(CRONS[0], prior='success',legacy=True)[0])
        self.assertIn('Refuse retries after any upload attempt', FLOW)
        self.assertIn('attempts/$i/jobs', FLOW)
        self.assertIn('python3 release_clock.py', FLOW)
        self.assertIn("if: needs.window.outputs.proceed == 'true'", FLOW)
        self.assertIn('name: "publish / ', FLOW)

    def test_retry_expiry_and_unconfirmed_receipts(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(
                os.environ, PLANNED_RELEASE='2026-12-21-17', GITHUB_EVENT_NAME='schedule'):
            original=Path.cwd()
            try:
                os.chdir(directory)
                then=clock.target('2026-12-21-17')
                clock.preflight(then)
                with self.assertRaisesRegex(RuntimeError, 'Expired'):
                    clock.preflight(then+timedelta(hours=7))
                Path('records').mkdir()
                record=dict(publication=dict(id='test',slot='2026-12-21-17',confirmed=False))
                Path('records/42.json').write_text(json.dumps(record))
                with self.assertRaisesRegex(RuntimeError, 'Existing upload'):
                    clock.preflight(then)
            finally:
                os.chdir(original)

    def test_private_test_public_production(self):
        test = (WORKFLOWS / 'youtube-upload-test.yml').read_text()
        self.assertIn('YOUTUBE_PRIVACY: private', test.split('Upload private video')[1])
        self.assertIn('YOUTUBE_PRIVACY: public', FLOW)
        self.assertIn('next_chunk(num_retries=3)', (ROOT / 'upload_youtube.py').read_text())

    def test_planned_upload_and_unconfirmed_receipt(self):
        try:
            import upload_youtube as upload
        except ImportError:
            self.skipTest('No Google client installed in offline runner')
        from unittest.mock import Mock
        plan=dict(privacyStatus='private',publishAt='2026-12-22T00:00:00Z')
        for actual in (plan, dict(privacyStatus='private')):
            with self.subTest(actual=actual), tempfile.TemporaryDirectory() as tmp, patch.dict(
                    os.environ, PLANNED_RELEASE='2026-12-22-00', YOUTUBE_PRIVACY='public'), patch.object(
                    upload,'MediaFileUpload'), patch.object(upload,'delivery',return_value=plan):
                original = Path.cwd()
                try:
                    os.chdir(tmp)
                    service=Mock()
                    from test_history import approved
                    from editorial import describe
                    from production import write, SCRIPT
                    story = approved()
                    write(SCRIPT, story)
                    os.environ['AUTO_REVIEW_MODE'] = '1'
                    meta = dict(title=story['title'][:95], description=describe(story))
                    self.assertIn(story['narration'].splitlines()[0], meta['description'])
                    insert=service.videos.return_value.insert
                    for bad in ('', '  ', None, '#Shorts', 'A different episode about a train.'):
                        with self.assertRaisesRegex(ValueError,'description|reviewed episode'):
                            upload.upload_video(service,'sample.mp4',dict(meta,description=bad))
                    insert.assert_not_called()
                    insert.return_value.next_chunk.return_value=(None,dict(id='test',status=actual, snippet=meta if actual==plan else {}))
                    if actual==plan:
                        upload.upload_video(service,'sample.mp4',meta)
                    else:
                        with self.assertRaisesRegex(RuntimeError, 'unconfirmed'):
                            upload.upload_video(service,'sample.mp4',meta)
                    receipt=json.loads(Path('output/publication.json').read_text())
                    self.assertEqual(receipt['slot'],'2026-12-22-00')
                    self.assertEqual(receipt['confirmed'], actual==plan)
                    self.assertEqual(receipt['description_confirmed'], actual==plan)
                    self.assertEqual(receipt['id'],'test')
                    self.assertEqual(receipt['publish_at'],actual.get('publishAt'))
                    self.assertEqual(insert.call_args.kwargs['body']['status']['publishAt'],plan['publishAt'])
                    with self.assertRaisesRegex(RuntimeError,'Existing upload'):
                        upload.upload_video(service,'sample.mp4',meta)
                    insert.assert_called_once()
                finally:
                    os.chdir(original)
