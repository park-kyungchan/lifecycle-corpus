"""specs/corpus.md R37: publish refuses a release that does not carry the store's open withdrawal rulings.

Runs on the scratch corpus, releases directory and store of ci/test_ont_release.py: its fake `ont` in every
`./check`, and the real `ont` when CORPUS_ONT_SCHEMA names the schema file.
"""
from collections import Counter
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parent


def load_harness():
    spec = importlib.util.spec_from_file_location('ont_release_harness', HERE / 'test_ont_release.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HARNESS = load_harness()


def build(x, *extra):
    # A release of the scratch corpus at its HEAD (the commit that adds the late item), parent the first release.
    p = subprocess.run(
        [sys.executable, '-I', '-B', str(HARNESS.RELEASE_TOOL), 'build',
         '--index', str(x.base / 'source.sqlite'), '--out', x.releases, '--corpus', x.corpus,
         '--eval', str(x.base / 'eval_good.json'), '--parent', x.release, *extra],
        capture_output=True, text=True, env=x._tool_env(),
    )
    if p.returncode != 0:
        raise AssertionError(f'build failed ({p.returncode}): {p.stderr}')
    return p.stdout.strip()


def rulings_file(x, name, rows):
    path = x.base / name
    path.write_text(''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows), encoding='utf-8')
    return str(path)


class RulingsGateCases:
    schema = None

    def make_scratch(self):
        x = HARNESS.scratch(schema=self.schema)
        self.addCleanup(x.close)
        return x

    def current(self, x):
        return (x.releases_path / 'current.json').read_bytes()

    def assert_applied_since(self, x, applied, actions):
        # The actions applied since `applied` (a list of x.applied()), as a multiset: the fake ont lists its log
        # oldest first, the real ont newest first, so the rows added are compared independently of the log's order.
        now = x.applied()
        self.assertEqual(len(now), len(applied) + len(actions), now)
        self.assertEqual(Counter(now) - Counter(applied), Counter(actions))

    def assert_refused(self, x, ident, items):
        before, applied, served = self.current(x), x.applied(), x.served()
        p = x.run('publish', ident)
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn('release: rulings_unserved: ' + ', '.join(items), p.stderr.splitlines())
        self.assertEqual((self.current(x), x.applied(), x.served()), (before, applied, served))

    def test_rulings_gate_refuses_a_release_without_the_open_rulings_and_accepts_the_reissue(self):
        x = self.make_scratch()
        a, c = x.items[0], x.items[2]
        # No open ruling: publish as before.
        self.assertEqual(x.run('publish', x.release).returncode, 0)
        for item in (a, c):
            self.assertNotEqual(x.run('withdraw', item, '--reason', 'w', crash='withdraw_publication:after').returncode, 0)
        open_rulings = {u['item']: u['ruling'] for u in x.status()['rulings_unserved']}
        self.assertEqual(sorted(open_rulings), [a, c])
        plain = build(x)
        partial = build(x, '--rulings', rulings_file(x, 'partial.jsonl', [
            {'item': a, 'path': 'palantir/docs/a.md', 'ruling': open_rulings[a], 'reason': 'w'}]))
        self.assertEqual(x.manifest(plain)['withdrawn'], [])
        # A release built without --rulings, one carrying only a, and the served release itself are refused,
        # each naming the items it does not withdraw, before any store action and with current.json unchanged.
        self.assert_refused(x, plain, [a, c])
        self.assert_refused(x, partial, [c])
        self.assert_refused(x, x.release, [a, c])
        reconciled = x.run('reconcile')
        self.assertEqual(reconciled.returncode, 2)
        self.assertIn('rulings_unserved', reconciled.stderr)
        # Reissue without --rulings reads the store's rulings; publish accepts the release it gives.
        applied = x.applied()
        reissued = x.run('reissue')
        self.assertEqual(reissued.returncode, 0, reissued.stderr)
        new = reissued.stdout.strip()
        self.assertEqual([w['item'] for w in x.manifest(new)['withdrawn']], [a, c])
        published = x.run('publish', new)
        self.assertEqual(published.returncode, 0, published.stderr)
        self.assertEqual((x.pointer(), x.served()), (new, new))
        self.assert_applied_since(x, applied, ['propose_release', 'publish_release'])
        self.assertEqual(x.status()['rulings_unserved'], [])

    def test_rulings_gate_passes_a_release_carrying_every_open_ruling(self):
        x = self.make_scratch()
        a = x.items[0]
        self.assertEqual(x.run('publish', x.release).returncode, 0)
        plain = build(x)
        self.assertEqual(x.run('withdraw', a, '--reason', 'w').returncode, 0)
        carried = x.manifest()['withdrawn']
        self.assertEqual([w['item'] for w in carried], [a])
        self.assert_refused(x, plain, [a])
        full = build(x, '--rulings', rulings_file(x, 'full.jsonl', carried))
        applied = x.applied()
        published = x.run('publish', full)
        self.assertEqual(published.returncode, 0, published.stderr)
        self.assertEqual((x.pointer(), x.served()), (full, full))
        self.assert_applied_since(x, applied, ['propose_release', 'publish_release'])
        # Once the ruling is closed, the store holds no open ruling and the plain build publishes as before.
        self.assertEqual(x.run('restore', a, '--reason', 'undo').returncode, 0)
        published = x.run('publish', plain)
        self.assertEqual(published.returncode, 0, published.stderr)
        self.assertEqual((x.pointer(), x.served()), (plain, plain))

    def test_rulings_gate_ignores_a_ruling_on_an_item_absent_at_the_commit(self):
        x = self.make_scratch()
        self.assertEqual(x.run('publish', x.release).returncode, 0)
        refused = x.run('withdraw', x.late, '--reason', 'w')
        self.assertEqual(refused.returncode, 2)
        self.assertIn('ruled_item_unknown', refused.stderr)
        # The late item is absent at the first release's commit: its publish is unchanged.
        before = self.current(x)
        again = x.run('publish', x.release)
        self.assertEqual(again.returncode, 0, again.stderr)
        self.assertEqual((self.current(x), x.served()), (before, x.release))
        # A build at the commit that holds the late item is refused, naming it.
        self.assert_refused(x, build(x), [x.late])


class FakeOntRulingsGateTest(RulingsGateCases, unittest.TestCase):
    schema = None


@unittest.skipUnless(os.environ.get('CORPUS_ONT_SCHEMA'), 'CORPUS_ONT_SCHEMA is not set')
class RealOntRulingsGateTest(RulingsGateCases, unittest.TestCase):
    @property
    def schema(self):
        return os.environ['CORPUS_ONT_SCHEMA']


if __name__ == '__main__':
    unittest.main()
