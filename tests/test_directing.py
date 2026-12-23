"""Offline regressions for the narration, crop and topic rotation."""
import unittest
from unittest.mock import patch

import generate_history as gen
import make_history_video as movie


class Directing(unittest.TestCase):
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
