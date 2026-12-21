import csv
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock,patch

import archives
import channel_stats
import editorial
import generate_history
import make_history_video as movie
import production
import retry_media
import source_review
import speech
import usage_history

TOPIC=['Ireland','1847','The Great Famine']

def story():
    return generate_history.generate_script(None,TOPIC)

def approved():
    data=story()
    data.update(status='AUTO_VERIFIED',automated_validation=dict(
        status='AUTO_VERIFIED',confidence='high',issues=[]),
        auto_verification=dict(status='AUTO_SOURCE_SUPPORTED',issues=[]),
        verified_sources=[p['url'] for p in data['source_evidence']])
    return data

class InSandbox(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir,os.getcwd())
        os.chdir(tmp.name)
        Path('output').mkdir()
        env=patch.dict(os.environ,{'HISTORY_RETRY':'1','HISTORY_MAX_ESTIMATE_USD':'0.40',
                                   'GITHUB_STEP_SUMMARY':'summary','GITHUB_RUN_ID':'123'})
        env.start()
        self.addCleanup(env.stop)

class Review(InSandbox):
    def test_edition_still_requires_review(self):
        data=story()
        self.assertEqual(editorial.issues(data),[])
        self.assertFalse(data['human_fact_checked'])
        self.assertRaises(ValueError,production.approved,data)
        ok=approved()
        production.approved(ok)
        ok['auto_verification']['issues']=['Wrong date']
        self.assertRaises(ValueError,production.approved,ok)

    def test_no_iteration_for_unused_editorial_topic(self):
        topic=['Somewhere','1930','A different topic']
        self.assertIsNone(generate_history.edition(topic))
        data=story()
        data['title']='An unrelated title'
        response=Mock(content=[Mock(type='text',text=json.dumps(data))],usage={})
        fake=Mock()
        fake.messages.create.return_value=response
        with patch.object(generate_history,'collect',return_value=data['source_evidence']):
            new=generate_history.generate_script(fake,topic)
        self.assertEqual(new['topic_focus'],topic[-1])
        self.assertNotIn('scene_labels',new)
        self.assertFalse(new['verified_sources'])

    def test_leaked_production_language(self):
        for phrase in ("Imagine a reconstruction of a farmer's daughter.",'Imagine, in reconstruction,',
                       'Sources give several reasons.','Beyond the statistics,','**Lowell**',
                       '[soft, reflective]','Camera pans left.','Visual prompt:'):
            data=story()
            data['narration']=phrase+' '+data['narration']
            self.assertIn('production language',editorial.issues(data)[0])
        self.assertFalse(editorial.FILLER.search('Schools in the South during Reconstruction.'))

    def test_repeated_statistic(self):
        self.assertTrue(editorial.close_repeat(
            "Nearly three-quarters of Lowell's mill workers were women. A magazine began. "
            "Beyond the statistics, nearly three-quarters of Lowell's mill workers were women, and some were writing."))
        self.assertFalse(editorial.close_repeat(story()['narration']))

    def test_numerals_and_approved_evidence(self):
        self.assertEqual(editorial.numbers('It was $3,400.25 and 18 percent.'),{'$3400.25','18%'})
        data=approved()
        data['title']='Why $17 Changed Hands'
        self.assertIn('unsupported',editorial.issues(data,True)[0])
        data=approved()
        data['verified_sources']=[data['verified_sources'][1]]
        self.assertIn('unsupported',editorial.issues(data,True)[0])

    def test_metadata(self):
        data=approved()
        text=editorial.describe(data)
        self.assertIn('HistoryReborn',text)
        self.assertIn('www.choctawnation.com',text)
        self.assertIn('www.irishtimes.com',text)
        self.assertNotIn('Studio',text)
        self.assertNotIn('**',text)
        self.assertFalse(editorial.link_ok('https://en.wikipedia.org.example.com/'))

    def test_fixed_archive_hosts_only(self):
        with patch('archives.requests.get') as fetch:
            self.assertEqual(archives.supplement('London https://example.org/test',{}),[])
            fetch.assert_not_called()
            fetch.return_value=Mock(status_code=200,content=(
                b'<p>The riders of the Pony Express crossed long distances on horseback in 1860.</p>'*6))
            result=archives.supplement('The Pony Express in 1860',{})
            self.assertTrue(result[0]['url'].startswith('https://www.nps.gov/'))
            self.assertIn('1860',result[0]['extract'])
            fetch.return_value.status_code=404
            self.assertEqual(archives.supplement('Pony Express',{}),[])

    def test_search_busy_then_direct_titles(self):
        response=Mock(status_code=200)
        response.json.return_value={'error':{'code':'cirrussearch-too-busy-error'}}
        with patch('source_review.time.sleep'), patch('source_review.requests.get',return_value=response) as get:
            self.assertEqual(source_review.wiki_search('history'),[])
            self.assertEqual(get.call_count,3)
        with patch.object(source_review,'ask',return_value=dict(titles=['A','B'],queries=['AB'])), \
             patch.object(source_review,'wiki_search',return_value=[]), \
             patch.object(source_review,'wiki_extract',return_value=['A']) as extract:
            self.assertEqual(source_review.collect({}),['A'])
            self.assertEqual(extract.call_args.args[0],['A','B'])

    def test_source_review_cannot_approve_unlinked_number(self):
        data=story()
        data['title']='An extra $123'
        path=Path('sample.json')
        path.write_text(json.dumps(data))
        with patch.object(source_review,'assess',return_value=(
                True,dict(issues=[],warnings=[]),[p['url'] for p in data['source_evidence']])):
            self.assertFalse(source_review.review(path))
        self.assertEqual(json.loads(path.read_text())['verified_sources'],[])

class Audio(InSandbox):
    def test_spelling_alignment(self):
        text='Lowell was a mill city. Jacob Riis worked in New York.'
        heard='Lel was a mill city Jacob Ree worked in New York'.split()
        raw=[(i,i+1,w) for i,w in enumerate(heard)]
        aligned, report=speech.align(text,raw,len(raw))
        self.assertEqual([x[2] for x in aligned],text.split())
        self.assertTrue(report['check_spelling'])
        self.assertIn('Riis',speech.srt(aligned))
        self.assertNotIn('Lel',speech.srt(aligned))
        self.assertEqual(movie.direct('Lowell and Riis'), 'Low-uhl and Reese')
        self.assertNotIn('[',movie.direct(story()['narration']))

    def test_bad_speech_aborts(self):
        for raw in [[(0,3,'imagine'),(3,6,'a'),(6,9,'reconstruction')],
                    [(0,1,'not'),(1,5,'this')], [(0,1,'hello'),(6,9,'again')]]:
            self.assertRaises(ValueError,speech.align,'hello again',raw,9)

    def test_cut_order_and_srt(self):
        text=story()['narration']
        words=text.split()
        raw=[(i*.4,(i+1)*.4,w) for i,w in enumerate(words)]
        aligned,_=speech.align(text,raw,len(words)*.4)
        shots=movie.timeline(text,aligned,len(words)*.4)
        self.assertEqual(shots[0][2],0)
        self.assertTrue(all(b>a for _,_,a,b in shots))
        self.assertTrue(all(a[3]==b[2] for a,b in zip(shots,shots[1:])))
        self.assertEqual(shots[-1][-1],round(len(words)*.4*movie.FPS))
        self.assertEqual({s[0] for s in shots},{1,2,3,4})
        self.assertEqual(speech.srt_time(59.9999),'00:01:00,000')

class Publishing(InSandbox):
    def test_after_failed_render_resume_without_calls(self):
        data=approved()
        production.write(production.SCRIPT,data)
        retry_media.save(production.SCRIPT,['123',editorial.PROMPT_VERSION,editorial.TEMPLATE])
        production.SCRIPT.unlink()
        with patch.object(production,'call',side_effect=AssertionError):
            production.prepare()
        self.assertTrue(production.SCRIPT.exists())
        self.assertTrue(Path('output/metadata.json').is_file())

    def test_cache_key_and_bytes(self):
        file=Path('output/voice.mp3')
        file.write_bytes(b'a')
        retry_media.save(file,'first')
        file.unlink()
        self.assertFalse(retry_media.restore(file,'second'))
        self.assertTrue(retry_media.restore(file,'first'))
        (retry_media.ROOT/'voice.mp3').write_bytes(b'b')
        self.assertFalse(retry_media.restore(file,'first'))

    def test_budget_precheck(self):
        usage_history.budget_check('text')
        production.write(usage_history.FILE,[dict(estimated_usd=.28)])
        self.assertRaises(RuntimeError,usage_history.budget_check,'voice')
        self.assertRaises(RuntimeError,usage_history.budget_check,'image',4)

    def test_keep_receipt_and_cost_per_thousand(self):
        production.write(production.SCRIPT,approved())
        production.write(Path('output/publication.json'),{'id':'demo','privacy':'public'})
        production.write(usage_history.FILE,[dict(estimated_usd=.21)])
        production.receipt()
        self.assertTrue(Path('records/123.json').exists())
        channel_stats.report([dict(id='demo',snippet=dict(title='=2+2',publishedAt='2026-01-01T01:00:00Z'),
            status=dict(privacyStatus='public'),statistics=dict(viewCount='500')),
            dict(id='test',status=dict(privacyStatus='private'))])
        with open('output/performance.csv',encoding='utf-8-sig') as file:
            records=list(csv.DictReader(file))
        self.assertEqual(len(records),1)
        self.assertEqual(records[0]['estimated_api_usd_per_1000_views'],'0.42')
        self.assertTrue(float(records[0]['age_hours'])>0)
        self.assertTrue(records[0]['title'].startswith("'"))

    def test_missing_cc_grant_never_reuploads(self):
        try:
            import upload_youtube as upload
        except ImportError:
            self.skipTest('Google client not installed in local offline runner')
        Path('output/captions.en.srt').write_text('test')
        with patch.dict(os.environ,{'YOUTUBE_CLIENT_ID':'id','YOUTUBE_CLIENT_SECRET':'example',
                        'YOUTUBE_REFRESH_TOKEN':'token'}), patch.object(upload,'Credentials') as creds, \
                        patch.object(upload,'build') as build:
            creds.return_value.granted_scopes=upload.SCOPES
            self.assertEqual(upload.attach_captions('demo'),'missing_scope')
            build.assert_not_called()
