"""Offline regressions for the narration, crop and topic rotation."""
import unittest
from unittest.mock import patch

import generate_history as gen
import make_history_video as movie


class Directing(unittest.TestCase):
    def test_previously_delivered_story_is_blocked_even_if_renamed(self):
        import json, tempfile, production
        from pathlib import Path
        text = "Workers carried the boards back to the boats and put them under the narrow deck."
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            row = dict(title="A Different Title", opening=text,
                       script_hash=production.cache.digest(text))
            (folder/"1.json").write_text(json.dumps(row))
            for title, body in [("Fresh", text), ("Fresh",text.upper()+" Again."),
                                ("A different title!", "New text")]:
                with self.assertRaises(ValueError):
                    production.check_original(dict(title=title,narration=body),folder)
            production.check_original(dict(title="Next",narration="Workers carried a sail."),folder)

    def test_reworded_focus_does_not_reset_event_history(self):
        old=["Vienna","1840","Building the railway"]
        repeat=["VIENNA!", "1840", "Railway building"]
        fresh=["Paris","1850","Building the railway"]
        with patch.object(gen,"TOPICS",[old,repeat,fresh]):
            selected=gen.select_topics(dict(used_topics=[gen.topic_id(old)]),1)
            self.assertEqual(selected,[fresh])
        self.assertIn("worker", gen.perspective(fresh))

    def test_keep_natural_reads_and_limit_tempo_nudges(self):
        # The flight runs naturally. The other reads get a modest lift.
        self.assertEqual(movie.paced_duration(136, 48.32), 48.32)
        for words, length in [(140, 55.84), (136, 55.96)]:
            target = movie.paced_duration(words, length)
            self.assertLess(target, length)
            self.assertGreaterEqual(target, length / 1.06)
        fast = movie.paced_duration(150, 46)
        self.assertGreater(fast, 46)
        self.assertLessEqual(fast, 46 / .94)
        self.assertEqual(movie.paced_duration(136, 43), 46)
        self.assertEqual(movie.paced_duration(136, 91), 89)
        self.assertRaises(ValueError, movie.paced_duration, 136, 0)

    def test_detail_cut_follows_the_opening_sentence(self):
        first = 'The plane rose off the rail. '
        text = '\n\n'.join([first + 'word '*26] + ['word '*32]*3).strip()
        timed = [(i*.4, (i+1)*.4, word) for i,word in enumerate(text.split())]
        shots = movie.timeline(text, timed, timed[-1][1])
        self.assertEqual(shots[1][2], round(timed[len(first.split())][0]*movie.FPS))
        starts = [a for _, j, a, _ in shots if j == 0]
        self.assertEqual(starts, [round(i*32*.4*movie.FPS) for i in range(4)])
        self.assertTrue(all(a[3] == b[2] for a,b in zip(shots,shots[1:])))
        self.assertTrue(all(b-a >= movie.FPS for _,_,a,b in shots))

    def test_zoom_keeps_headroom_and_center_detail(self):
        for scene in range(1,5):
            for j in range(5):
                z,z2,x,y,x2,y2 = movie.framing(scene,j)
                for zoom, left, top in [(z,x,y),(z2,x2,y2)]:
                    margin = 1 - 1/zoom
                    self.assertLessEqual(margin*top, .03)
                    self.assertLessEqual(margin*max(left,1-left), .2)
        self.assertEqual(movie.framing(1,0)[0], 1)
        self.assertEqual(movie.framing(4,2,True)[1], 1)

    def test_category_and_action_selection_preserve_rotation(self):
        self.assertEqual(gen.topic_category(['Warsaw','1930','City life']), 'L')
        self.assertEqual(gen.topic_category(['Norway','900','A working day']), 'L')
        self.assertEqual(gen.topic_category(['Spain','1918','Influenza pandemic']), 'D')
        old = ['Paris','1800','A day in town']
        generic = ['Vienna','1840','A day in town']
        repeat = ['Paris','1900','Opening the railway']
        visible = ['Meiji Japan','1872','Opening the first railway']
        war = ['West Berlin','1948','The Berlin Airlift']
        history = dict(used_topics=[gen.topic_id(old)],rotation_index=2)
        with patch.object(gen,'TOPICS',[old, generic, repeat, visible, war]):
            self.assertEqual(gen.select_topics(history,1), [visible])
            self.assertEqual(gen.select_topics(history,1), [war])
        self.assertEqual(history['rotation_index'], 4)
        self.assertEqual(history['used_topics'], [gen.topic_id(old)])

    def test_hand_written_episode_is_still_pending_and_draws_the_two_letters(self):
        import editorial
        import production
        import speech
        topic = ['Joseon Korea', '1446', 'King Sejong and the creation of Hangul']
        with patch.object(gen, 'collect', side_effect=AssertionError):
            data = gen.generate_script(None, topic)
        self.assertEqual(data['status'], 'PENDING_FACT_CHECK')
        self.assertFalse(data['verified_sources'])
        self.assertEqual(editorial.issues(data), [])
        self.assertRaises(ValueError, production.approved, data)
        text = data['narration']
        words = [(i*.35, (i+1)*.35, w) for i,w in enumerate(text.split())]
        art = movie.letter_graphics(text, words)
        self.assertEqual(sum(s.startswith('Dialogue: 2,') for s in art), 3)
        self.assertEqual(sum(s.startswith('Dialogue: 3,') for s in art), 10)
        self.assertIn(movie.stamp(words[6][0]), art[0])
        self.assertFalse(movie.letter_graphics(text.replace('Hangul','another'),words))
        self.assertEqual([w for group in speech.phrases(words, lambda s: len(s)<20,4,2.1)
                          for w in group],words)

    def test_clean_names_and_approved_words_in_both_caption_tracks(self):
        import speech
        text = 'The rider took the mail from St. Joseph to Sacramento in about 10 days.'
        words = [(i*.32,(i+1)*.32,w) for i,w in enumerate(text.split())]
        self.assertIn('St. Joseph', speech.srt(words))
        groups = list(speech.phrases(words, lambda s: len(s)<=21, 4, 2.1))
        self.assertIn('St. Joseph', '|'.join(' '.join(w for _,_,w in g) for g in groups))
        self.assertIn('10 days.', ' '.join(w for _,_,w in groups[-1]))
        self.assertTrue(all(len(g)<=4 for g in groups))

    def test_detail_cut_and_continuity_in_later_paragraphs(self):
        paragraph = 'The rider held the bag. ' + 'word '*25
        text = '\n\n'.join([paragraph]*4)
        words = [(i*.41,(i+1)*.41,w) for i,w in enumerate(text.split())]
        shots = movie.timeline(text, words, words[-1][1])
        self.assertTrue(all(b-a>=movie.FPS for _,_,a,b in shots))
        for scene in range(1,5):
            detail = next(a for s,j,a,b in shots if s==scene and j==1)
            self.assertEqual(detail,round(words[30*(scene-1)+5][0]*movie.FPS))
