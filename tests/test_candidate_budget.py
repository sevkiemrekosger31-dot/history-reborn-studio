"""Replay the costly rejection with no network calls, paid generation or uploads."""
import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import editorial
import generate_history as gen
import production
import revise_history
import source_review
import usage_history as cost
import verify_history


class CandidateBudget(unittest.TestCase):
    def setUp(self):
        # Keep simulated approvals and spend out of the actual Actions log.
        log = contextlib.redirect_stdout(io.StringIO())
        log.__enter__()
        self.addCleanup(log.__exit__, None, None, None)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(temp.name)
        Path('output').mkdir()
        env = patch.dict(os.environ, {
            'GITHUB_RUN_ID': 'offline', 'GITHUB_STEP_SUMMARY': 'summary',
            'HISTORY_MAX_ESTIMATE_USD': '0.40', 'HISTORY_RETRY': '',
            'ANTHROPIC_API_KEY': 'local-unit-test', 'HISTORY_INDEX': '1',
            'SCRIPTS_PER_RUN': '1',
        })
        env.start()
        self.addCleanup(env.stop)
        self.reserves = [s['topic'] for s in gen.reserve_stories()]

    def spent(self, amount):
        production.write(cost.FILE, [dict(estimated_usd=amount)])

    def test_replay_estimates(self):
        # First refusal in run 51179548470. A rewrite and recheck cost
        # another 0.08789 before the original code switched topics.
        self.spent(.06944)
        bad = dict(automated_validation=dict(issues=['a', 'b', 'c', 'd', 'e']))
        self.assertFalse(production.worth_revising(bad, 1))
        self.assertTrue(production.worth_revising(
            dict(automated_validation=dict(issues=['date'], warnings=['x']*4)), 1))
        self.spent(.15733)
        self.assertFalse(cost.can_finish('draft'))
        self.assertTrue(cost.can_finish('history'))
        self.spent(.22250)
        self.assertFalse(production.worth_revising({}, 2))
        self.spent(.26459)
        for stage in ('refill','draft','revision','history','sources','voice','whisper','image'):
            self.assertFalse(cost.can_finish(stage))

    def test_invalid_budget_never_selects_a_draft(self):
        for limit in ('nan', 'inf', '0', '-0.1'):
            with patch.dict(os.environ, {'HISTORY_MAX_ESTIMATE_USD':limit}), \
                    patch.object(production, 'call', side_effect=AssertionError):
                with self.assertRaisesRegex(RuntimeError, 'Invalid estimated'):
                    production.prepare()

    def test_resume_uses_only_unspent_budget_and_keeps_both_reviews(self):
        # Two rejected drafts in run 51862495013 left room for reviews and
        # four original images, but not a third search and draft.
        self.spent(.16909)
        with patch.dict(os.environ, HISTORY_RETRY='1'):
            production.cache.save(cost.FILE, 'offline')
            cost.FILE.unlink()
            gen.HISTORY_FILE.write_text(json.dumps(dict(
                used_topics=[gen.topic_id(t) for t in self.reserves[:3]])))
            def run(module, *args):
                if module == 'generate_history.py':
                    with patch('anthropic.Anthropic') as api, patch.object(gen, 'collect', side_effect=AssertionError):
                        gen.main()
                        api.return_value.messages.create.assert_not_called()
                    return 0
                self.assertEqual(module, 'verify_history.py')
                self.assertEqual(json.loads(args[0].read_text())['topic_focus'], self.reserves[3][2])
                return 1
            with patch.object(production,'call',side_effect=run):
                with self.assertRaisesRegex(RuntimeError,'Historical review incomplete'):
                    production.prepare(require_prior_usage=True)
            self.assertEqual(cost.estimated_total(), .16909)
            self.assertFalse(production.SCRIPT.exists())
            self.assertNotIn(self.reserves[3], gen.unused_reserves(gen.load_history()))

    def test_retry_never_resets_a_missing_or_unknown_balance(self):
        with patch.dict(os.environ, HISTORY_RETRY='1'), patch.object(production,'call',side_effect=AssertionError):
            with self.assertRaisesRegex(RuntimeError,'Missing prior usage'):
                production.prepare(require_prior_usage=True)
            self.spent(None)
            production.cache.save(cost.FILE, 'offline')
            with self.assertRaisesRegex(RuntimeError,'Unpriced prior usage'):
                production.prepare(require_prior_usage=True)

    def test_recovered_candidate_needs_positive_historical_and_source_reviews(self):
        previous = [gen.topic_id(t) for t in self.reserves[:3]]
        gen.HISTORY_FILE.write_text(json.dumps(dict(used_topics=previous)))
        self.spent(.16909)
        with patch.dict(os.environ, HISTORY_RETRY='1'), patch('anthropic.Anthropic') as api:
            production.cache.save(cost.FILE,'offline')
            cost.FILE.unlink()
            def run(module, *args):
                if module=='generate_history.py':
                    gen.main()
                    return 0
                path = args[0]
                if module=='verify_history.py':
                    self.spent(.18009)
                    ok=dict(approved=True,confidence='high',issues=[],warnings=[],explanation='simulated')
                    with patch.object(verify_history,'ask_claude',return_value=ok):
                        verify_history.verify_history(path)
                    return 0
                if module=='source_review.py':
                    self.spent(.20709)
                    urls=[s['url'] for s in json.loads(path.read_text())['source_evidence']]
                    ok=dict(approved=True,supported_source_urls=urls,issues=[],warnings=[])
                    with patch.object(source_review,'ask',return_value=ok):
                        return 0 if source_review.review(path) else 2
                raise AssertionError(module)
            with patch.object(production,'call',side_effect=run) as calls:
                production.prepare(require_prior_usage=True)
            self.assertEqual([c.args[0] for c in calls.call_args_list],
                             ['generate_history.py','verify_history.py','source_review.py'])
            production.approved(json.loads(production.SCRIPT.read_text()))
            self.assertTrue(cost.can_finish('voice'))
            self.assertEqual(cost.estimated_total(),.20709)
            self.assertFalse(Path('output/publication.json').exists())
            api.return_value.messages.create.assert_not_called()

    def test_empty_reserve_uses_feedback_only_if_full_review_fits(self):
        bad = dict(automated_validation=dict(issues=['chronology', 'date', 'scope']))
        gen.HISTORY_FILE.write_text(json.dumps(dict(used_topics=[gen.topic_id(t) for t in self.reserves])))
        self.spent(.08591)
        self.assertTrue(production.worth_revising(bad, 1))
        self.spent(.16909)
        self.assertFalse(production.worth_revising(bad, 1))
        with self.assertRaises(cost.BudgetStop):
            gen.candidates(gen.load_history(), 1, 1, None)

    def test_unused_reserves_and_exhaustion(self):
        history = dict(used_topics=[], generated_topics=self.reserves.copy())
        self.assertTrue(self.reserves)
        self.assertEqual(len(self.reserves), len(set(map(gen.topic_id, self.reserves))))
        with patch.object(gen,'collect',side_effect=AssertionError):
            for topic in self.reserves:
                self.assertNotIn(topic, gen.select_topics(history, len(gen.TOPICS)))
                self.assertEqual(gen.candidates(history,1,2,None), [topic])
                story = gen.generate_script(None, topic)
                self.assertFalse(story['verified_sources'])
                self.assertFalse(story['human_fact_checked'])
                self.assertEqual(editorial.issues(story), [])
                self.assertEqual(len(story['scene_labels']), 4)
                self.assertTrue(all(editorial.link_ok(s['url']) for s in story['source_evidence']))
                self.assertRaises(ValueError, production.approved, story)
                history['used_topics'].append(gen.topic_id(topic))
        regular = gen.candidates(history,1,2,None)
        self.assertTrue(regular)
        self.assertFalse(set(map(gen.topic_id, regular)) & set(history['used_topics']))
        self.spent(.16)
        self.assertRaises(cost.BudgetStop, gen.candidates, history, 1, 2, None)

    def exercise(self, reject_sources=False, missing=False, repair=False):
        operations = []
        primary = ['Ireland', '1847', 'The Great Famine']

        def execute(module, *args):
            operations.append(module)
            if module == 'generate_history.py':
                if os.environ['HISTORY_INDEX'] == '1':
                    self.spent(.05818)
                    if missing:
                        return 2
                    with patch.object(gen, 'candidates', return_value=[primary]):
                        gen.main()
                else:
                    gen.main()
                return 0
            path = args[0]
            if module == 'revise_history.py' and repair:
                self.assertEqual(operations.count(module), 1)
                with patch.object(revise_history, 'ask', return_value={
                        'title': 'How Riders Carried the Mail by Horse'}) as ask:
                    revise_history.revise(path)
                self.assertLessEqual(ask.call_args.kwargs['max_tokens'], 4000)
                self.assertRaises(ValueError, production.approved, json.loads(path.read_text()))
                self.spent(.151)
                return 0
            if module == 'verify_history.py':
                first = os.environ['HISTORY_INDEX'] == '1'
                corrected = 'revise_history.py' in operations
                blocked = first or (repair and not reject_sources and not corrected)
                self.spent(.06944 if first else .160 if corrected else
                           .123704 if blocked else .07944)
                result = dict(approved=not blocked, confidence='high', warnings=[],
                              issues=['scope','date','focus'] if blocked else [], explanation='')
                with patch.object(verify_history, 'ask_claude', return_value=result):
                    verify_history.verify_history(path)
                return 0
            if module == 'source_review.py':
                self.spent(.184 if 'revise_history.py' in operations else
                           .16909 if reject_sources and not repair else .121)
                urls = [p['url'] for p in json.loads(path.read_text())['source_evidence']]
                result = dict(approved=not reject_sources, supported_source_urls=urls,
                              issues=['contradiction'] if reject_sources else [], warnings=[])
                with patch.object(source_review, 'ask', return_value=result):
                    return 0 if source_review.review(path) else 2
            raise AssertionError('Unexpected operation: '+module)

        with patch('anthropic.Anthropic') as api, patch.object(gen,'collect',side_effect=AssertionError), \
                patch.object(production,'call',side_effect=execute):
            if reject_sources:
                with self.assertRaisesRegex(RuntimeError,'No fully reviewed story'):
                    production.prepare()
                self.assertFalse(production.SCRIPT.exists())
                self.assertFalse(Path('output/metadata.json').exists())
            else:
                production.prepare()
                data = json.loads(production.SCRIPT.read_text())
                production.approved(data)
                self.assertEqual(data['topic_focus'], self.reserves[0][2])
                self.assertIn(gen.topic_id(self.reserves[0]), gen.load_history()['used_topics'])
            api.return_value.messages.create.assert_not_called()
        self.assertEqual(operations.count('generate_history.py'), 2)
        self.assertEqual(operations.count('verify_history.py'), (1 if missing else 2) + int(repair))
        self.assertEqual(operations.count('source_review.py'), 1 + int(repair and reject_sources))
        self.assertEqual(operations.count('revise_history.py'), int(repair))
        if repair:
            self.assertEqual(operations[-3:], ['revise_history.py','verify_history.py','source_review.py'])
        self.assertFalse(Path('output/publication.json').exists())

    def test_rejected_primary_uses_reviewed_reserve(self):
        self.exercise()

    def test_missing_candidate_also_uses_reviewed_reserve(self):
        self.exercise(missing=True)

    def test_rejected_reserve_is_never_approved(self):
        self.exercise(reject_sources=True)

    def test_december_26_rejection_allows_one_correction_and_both_reviews(self):
        self.exercise(repair=True)

    def test_source_rejection_after_correction_blocks_publication(self):
        self.exercise(reject_sources=True, repair=True)

    def test_limited_revision_with_no_more_local_stories(self):
        self.spent(.123704)
        self.assertFalse(cost.can_finish('revision'))
        gen.HISTORY_FILE.write_text(json.dumps(dict(used_topics=[gen.topic_id(t) for t in self.reserves])))
        data = gen.generate_script(None, self.reserves[4])
        data['automated_validation'] = dict(issues=['scope','date','participants','order'],
                                            warnings=['later account'])
        data['verified_sources'] = ['stale']
        data['auto_verification'] = dict(issues=['wrong attribution'])
        self.assertTrue(production.worth_revising(data, 1))
        prompt, model, limit, compact = revise_history.revision_plan(data)
        self.assertTrue(compact)
        self.assertIn('wrong attribution', prompt)
        self.assertIn('later account', prompt)
        self.assertEqual(model, 'claude-sonnet-5-5')
        self.assertLessEqual(.123704 + ((len(prompt.encode()) + 1024)*2 + limit*10)/1e6
                             + .021 + .035 + .009 + 4*.036, .40000001)
        path = Path('candidate.json')
        production.write(path, data)
        for bad in ({'verified_sources':['injected']}, {'status':'AUTO_VERIFIED'}, {},
                    {'visual_prompts':['one']}, {'historical_claims':[]},
                    {'title':data['title']}, {'source_evidence':[]}):
            with patch.object(revise_history, 'ask', return_value=bad), self.assertRaises(ValueError):
                revise_history.revise(path)
            self.assertEqual(json.loads(path.read_text()), data)
        with patch.object(revise_history,'ask',return_value={'title':'How Big Was the Baltimore Flag?'}):
            revise_history.revise(path)
        after = json.loads(path.read_text())
        for field in ('visual_prompts','scene_labels','topic_focus','source_evidence'):
            self.assertEqual(after[field],data[field])
        self.assertFalse(after['verified_sources'])
        self.assertNotIn('auto_verification', after)
        self.assertNotIn('automated_validation', after)
        self.assertRaises(ValueError, production.approved, after)
        self.spent(.16909)
        with patch.object(revise_history,'ask',side_effect=AssertionError), self.assertRaises(cost.BudgetStop):
            revise_history.revise(path)

    def test_real_receipts_restrict_all_text_operations(self):
        for stage, cap in [('draft',12000),('history',8000),('sources',16000),('voice',6500)]:
            self.spent(0)
            spare = cost.budget_check(stage)
            self.spent(spare - .040)
            self.assertEqual(cost.text_limit(cost.TEXT_MODEL, 'é'*1000, stage, cap, 2000),3395)
            self.assertRaises(cost.BudgetStop, cost.text_limit, cost.TEXT_MODEL, 'é'*10000, stage, cap, 2000)
        self.spent(None)
        self.assertRaisesRegex(RuntimeError,'Unpriced',cost.budget_check,'history')

    def test_no_retry_after_infrastructure_failure(self):
        with patch.object(production, 'call', return_value=1) as operation:
            with self.assertRaisesRegex(RuntimeError,'Could not generate'):
                production.prepare()
        operation.assert_called_once_with('generate_history.py')

    def test_rewrite_keeps_feedback_once_and_drops_old_approvals(self):
        story = gen.generate_script(None, self.reserves[0])
        updated = story.copy()
        story['automated_validation'] = dict(issues=['specific blocker'], warnings=['scope warning'])
        story['number_evidence'] = ['redundant excerpt']
        story['verified_sources'] = ['old URL']
        path = Path('candidate.json')
        production.write(path,story)
        with patch.object(revise_history,'ask',return_value=updated) as ask:
            revise_history.revise(path)
        prompt = ask.call_args.args[0]
        self.assertEqual(prompt.count('specific blocker'),1)
        self.assertIn('scope warning', prompt)
        self.assertNotIn('redundant excerpt', prompt)
        changed = json.loads(path.read_text())
        self.assertEqual(changed['status'], 'PENDING_FACT_CHECK')
        self.assertNotIn('automated_validation', changed)
        self.assertFalse(changed['verified_sources'])
        self.assertRaises(ValueError, production.approved, changed)
