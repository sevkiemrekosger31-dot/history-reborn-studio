"""Is every episode on the shelf fit to air, and can nothing air twice? Runs offline and publishes nothing."""
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import publish
import stock

KINDS = ('shorts', 'films')


def inspect(kind, name):
    """Load and draw one episode in its own process, because the picture size is fixed per process."""
    env = dict(os.environ, HR_EPISODE=f'{kind}/{name}.py', HR_SIZE='1920x1080' if kind == 'films' else '1080x1920')
    done = subprocess.run([sys.executable, '-c', PROBE], cwd=ROOT, env=env, capture_output=True, text=True)
    if done.returncode:
        raise AssertionError(f'{name} does not run:\n' + done.stderr[-1500:])
    return json.loads(done.stdout.strip().splitlines()[-1])


PROBE = r'''
import json, os, numpy as np, cv2
from studio import cut, film
path = os.environ['HR_EPISODE']
m = film.load(path)
s = film.scene_of(m, cut.guess(m.LINES))
small = lambda t: cv2.resize(film.raw(s, t, False), (54, 54), interpolation=cv2.INTER_AREA).astype(np.float32)
spoken = [i for i, (a, b) in enumerate(s.q) if b > a]                  # cut lines have no picture
views = [small(s.q[i][0] + (s.q[i][1] - s.q[i][0]) * .7) for i in spoken]
first, soon = small(0.), small(.5)
f = cut.Frame(s, 0., film.FPS); m.cover(f); poster = f.done()
from studio import sound
mix = sound.Mix(s.total, 1, s.q, loop=not cut.WIDE)
m.sound(mix)
print(json.dumps(dict(
    id=m.ID, topic=m.TOPIC, title=m.TITLE, about=m.ABOUT, tags=m.TAGS, sources=m.SOURCES, total=s.total, pacing=film.pacing(s),
    lines=[cut.plain(sp or c) for c, sp, _ in m.LINES if c], captions=[c for c, _, _ in m.LINES if c], description=film.description(m, s),
    chapters=sorted(getattr(m, 'CHAPTERS', {})), starts=[a for a, _ in s.q],
    opening=float(first.std()), moves=float(abs(soon - first).mean()), empty=[i + 1 for i, v in enumerate(views) if v.std() < 4],
    same=[i + 1 for i in range(1, len(views)) if abs(views[i] - views[i - 1]).mean() < .12], poster=[list(poster.shape), float(poster.std())],
    loud=float(abs(mix.effects).max()), voices=len(m.LINES))))
'''


class Shelf(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.all = {(k, n): inspect(k, n) for k in KINDS for n in stock.waiting(k)}

    def test_files_and_queue_agree(self):
        for kind in KINDS:
            names = stock.queue(kind)
            self.assertEqual(len(names), len(set(names)), 'An episode is listed twice')
            files = {p.stem for p in (ROOT / kind).glob('*.py') if '_' not in p.stem}
            self.assertEqual(files, set(names), f'{kind}: every episode file belongs in queue.json, and nothing else')
            for name in names:
                self.assertRegex(name, r'^[a-z0-9]+(-[a-z0-9]+)*$')

    def test_text(self):
        for (kind, name), e in self.all.items():
            with self.subTest(name):
                self.assertEqual(e['id'], name)
                self.assertEqual(e['title'], publish.title_of(kind, name))
                self.assertTrue(15 <= len(e['title']) <= 90, e['title'])
                self.assertTrue(80 <= len(e['about']) <= 700)
                self.assertTrue(3 <= len(e['tags']) <= 12)
                self.assertGreaterEqual(len({u for _, u in e['sources']}), 8 if kind == 'films' else 3, 'More sources needed')
                for fact, url in e['sources']:
                    self.assertTrue(url.startswith('https://') and len(fact) > 8, url)
                self.assertLess(len(e['description'].encode()), 4900)
                self.assertIn('AI-generated', e['description'])
                for text in [e['title'], e['about'], *e['captions']]:
                    self.assertNotRegex(text, r'[<>]|[^\x20-\x7e\u00b0\u2019\u00e0-\u00ff]', text)
                for c in e['captions']:
                    self.assertEqual(c.count('*') % 2, 0, 'Unpaired * in: ' + c)

    def test_pace(self):
        for (kind, name), e in self.all.items():
            with self.subTest(name):
                self.assertEqual(e['pacing'], [])
                low, high = (300, 640) if kind == 'films' else (20, 34)
                self.assertTrue(low <= e['total'] <= high, f"{e['total']:.0f}s")
                if kind == 'films':                             # YouTube needs three chapters of at least 10 s, the first at 0:00
                    marks = [0.] + [e['starts'][i] for i in e['chapters'][1:]]
                    self.assertEqual(e['chapters'][0], 0)
                    self.assertGreaterEqual(len(marks), 5)
                    self.assertTrue(all(b - a >= 10 for a, b in zip(marks, marks[1:] + [e['total']])), 'Chapter shorter than 10 s')

    def test_pictures(self):
        for (kind, name), e in self.all.items():
            with self.subTest(name):
                self.assertGreater(e['opening'], 14, 'The opening frame is nearly empty')
                self.assertGreater(e['moves'], .2, 'Nothing moves in the first half second')
                self.assertEqual(e['empty'], [], 'Empty pictures at these lines')
                self.assertEqual(e['same'], [], 'These lines repeat the picture before them')
                self.assertEqual(e['poster'][0], [1080, 1920, 3] if kind == 'films' else [1920, 1080, 3])
                self.assertGreater(e['poster'][1], 25, 'The cover is too flat')
                self.assertGreater(e['loud'], .05, 'No sound effects')

    def test_nothing_repeats(self):
        """One story per video: no second video on a subject, no continuation, no recycled script."""
        rows = list(self.all.items())
        topics = [(k, e['topic'].casefold()) for (k, _), e in rows]
        self.assertEqual(len(topics), len(set(topics)), 'A subject appears twice')
        titles = [stock.key(e['title']) for _, e in rows]
        self.assertEqual(len(titles), len(set(titles)))
        words = lambda e: {w for t in e['lines'] for w in re.findall(r'[a-z]{5,}', t.lower())}
        bags = [words(e) for _, e in rows]
        own = [{w for w in bag if sum(w in other for other in bags) < 3} for bag in bags]     # leave out everyday words
        for i, (a, x) in enumerate(rows):
            self.assertNotRegex(' '.join([x['title'], *x['lines']]).lower(), r'\bpart (one|two|three|\d)\b|to be continued|full video|next episode', a)
            for j in range(i + 1, len(rows)):
                u, v = own[i], own[j]
                self.assertLess(len(u & v) / max(1, min(len(u), len(v))), .40, f'{a} and {rows[j][0]} tell nearly the same story')

    def test_narration_is_not_overcrowded(self):
        for (kind, name), e in self.all.items():
            for line in e['lines']:
                self.assertLessEqual(len(line), 165 if kind == 'films' else 95, line)


class LateCovers(unittest.TestCase):
    """A cover that YouTube refused is tried again with the next Short. A video is never touched."""
    def run_with(self, answers):
        import json, os, tempfile
        import publish
        rows = {'1': 'accepted', '2': 'thumbnail_set_403', '3': 'refused_403', '4': None}
        here, calls = os.getcwd(), []
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:
                Path('records').mkdir()
                for n, state in rows.items():
                    Path('records', n + '.json').write_text(json.dumps(dict(episode='e' + n, kind='shorts', publication=dict(id='id' + n, uploaded_at='2026-01-0' + n, cover=state))))
                youtube = Mock()
                with patch.dict('sys.modules', upload_youtube=Mock()), patch.object(publish.subprocess, 'run') as draw, \
                        patch.object(publish, 'set_cover', side_effect=lambda y, v, p, w: calls.append(v) or answers.pop(0)), patch.object(publish, 'push') as save:
                    publish.covers()
                return calls, draw.call_count, save.call_count, {n: json.loads(Path('records', n + '.json').read_text())['publication']['cover'] for n in rows}
            finally:
                os.chdir(here)

    def test_accepted_later(self):
        calls, drawn, saved, state = self.run_with(['accepted', 'accepted'])
        self.assertEqual((calls, drawn, saved), (['id2', 'id3'], 2, 2))
        self.assertEqual(state, {'1': 'accepted', '2': 'accepted', '3': 'accepted', '4': None})

    def test_waits_while_youtube_works_on_the_video(self):
        import publish
        now = datetime.now(timezone.utc)
        self.assertLess(publish.age(now.isoformat()), 3600)
        self.assertGreater(publish.age((now - timedelta(hours=2)).isoformat().replace('+00:00', 'Z')), 3600)
        self.assertEqual(publish.age(None), float('inf'))

    def test_still_refused(self):
        calls, drawn, saved, state = self.run_with(['refused_403'])
        self.assertEqual((calls, saved, state['2']), (['id2'], 0, 'thumbnail_set_403'))


class Choice(unittest.TestCase):
    def test_never_twice(self):
        rows = [dict(kind='shorts', episode='a'), dict(kind='films', episode='b')]
        with patch.object(stock, 'queue', return_value=['a', 'b', 'c']), patch.object(stock, 'records', return_value=rows):
            self.assertEqual(stock.waiting('shorts'), ['b', 'c'])
            self.assertEqual(stock.waiting('films'), ['a', 'c'])
            titles = dict(b='The Big Ship!', c='Another').get
            self.assertEqual(stock.choose('shorts', titles, ['the big ship']), 'c')
            self.assertEqual(stock.choose('shorts', titles, ['The big ship', 'ANOTHER']), '')

    def test_film_every_three_days(self):
        at = lambda *a: datetime(*a, tzinfo=timezone.utc)
        noon = datetime.combine(stock.FIRST, datetime.min.time(), stock.TZ).replace(hour=9).astimezone(timezone.utc)
        self.assertEqual(stock.film_due([], noon - timedelta(days=1))[0], '')
        self.assertEqual(stock.film_due([], noon)[0], str(stock.FIRST))
        rows = [dict(kind='films', episode='x', day='2027-01-04')]
        self.assertEqual(stock.film_due(rows, at(2027, 1, 6, 15))[0], '')
        self.assertEqual(stock.film_due(rows, at(2027, 1, 7, 15))[0], '2027-01-07')
        self.assertEqual(stock.film_due(rows, at(2027, 1, 8, 4))[0], '')      # 11 pm in New York
        plan = stock.film_plan('2027-01-07', at(2027, 1, 7, 12))
        self.assertEqual(plan, dict(privacyStatus='private', publishAt='2027-01-07T20:00:00Z'))
        self.assertEqual(stock.film_plan('2027-07-07', at(2027, 7, 7, 12))['publishAt'], '2027-07-07T19:00:00Z')
        self.assertEqual(stock.film_plan('2027-01-07', at(2027, 1, 7, 21)), dict(privacyStatus='public'))
        with self.assertRaises(RuntimeError):
            stock.film_plan('2027-01-07', at(2027, 1, 9, 12))

    def test_upload_needs_main_and_a_reservation(self):
        for env in ({}, dict(GITHUB_REF='refs/heads/other', YOUTUBE_PRIVACY='public')):
            with patch.dict(os.environ, env, clear=True), self.assertRaisesRegex(RuntimeError, 'not authorized'):
                publish.upload('shorts', 'x')


class Workflows(unittest.TestCase):
    def test_order_and_no_paid_calls(self):
        flows = {n: (ROOT / '.github/workflows' / n).read_text() for n in ('full-auto.yml', 'long-film.yml', 'check-episodes.yml')}
        for name, text in flows.items():
            for paid in ('ANTHROPIC', 'OPENAI', 'FISH_AUDIO'):
                self.assertNotIn(paid, text, name)
        shorts, film, check = flows.values()
        order = lambda text, *steps: [text.index(s) for s in steps]
        a = order(shorts, 'preflight()', 'publish.py pick shorts', 'studio.film', 'publish.py upload shorts', 'publish.py record shorts')
        b = order(film, 'publish.py pick films', 'studio.film', 'publish.py reserve films', 'publish.py upload films', 'publish.py record films')
        self.assertEqual((a, b), (sorted(a), sorted(b)))
        self.assertNotIn('secrets.', check)
        self.assertNotIn('publish.py', check.split('jobs:')[1])
        self.assertIn('contents: read', check)


if __name__ == '__main__':
    unittest.main()
