"""specs/corpus.md R42: publish-time sealed evaluation (--eval / --gold) and record-eval bootstrap.

Runs on the scratch corpus, releases directory and store of ci/test_ont_release.py: its fake `ont` in every
`./check`, and the real `ont` when CORPUS_ONT_SCHEMA names corpus schema v2.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def load_harness():
    spec = importlib.util.spec_from_file_location('ont_release_harness', HERE / 'test_ont_release.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HARNESS = load_harness()
GOLD_SRC = ROOT / 'ci/gold/retrieval.jsonl'


def _sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _sample_gold_rows():
    seen = {}
    for line in GOLD_SRC.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        cls = row['class']
        if cls not in seen and cls in ('documentation', 'blog', 'transcript'):
            seen[cls] = row
        if len(seen) == 3:
            break
    return [seen['documentation'], seen['blog'], seen['transcript']]


def _make_eval_payload(doc=0.8, blog=0.8, transcript=0.8, defects=0, gold_sha=None, release=None, misses=0):
    gold_sha = gold_sha or hashlib.sha256(b'build-gate-gold\n').hexdigest()
    def _cls(v):
        return {'hit_at': {'3': v, '5': v, '10': v}, 'n': 1}
    by_class = {}
    if doc is not None:
        by_class['documentation'] = _cls(doc)
    if blog is not None:
        by_class['blog'] = _cls(blog)
    if transcript is not None:
        by_class['transcript'] = _cls(transcript)
    return {
        'authority': {'rows': 2, 'transcript_first': defects},
        'by_class': by_class,
        'by_stratum': {'general': _cls(doc if doc is not None else 0.0)},
        'gold_sha256': gold_sha,
        'hit_at': {'3': doc, '5': doc, '10': doc},
        'median_seconds': 0.01,
        'misses': misses,
        'mode': 'lexical',
        'n': 3,
        'release': release,
        'searched': 3,
        'unsearched': 0,
        'vector_db': None,
    }


def _build_plain(x, *, db_path=None, built_at='2026-01-02T00:00:00Z', parent=None):
    cmd = [
        sys.executable, '-I', '-B', str(HARNESS.RELEASE_TOOL), 'build',
        '--index', str(db_path or (x.base / 'source.sqlite')),
        '--out', x.releases, '--corpus', x.corpus,
        '--built-at', built_at,
    ]
    if parent is not None:
        cmd += ['--parent', parent]
    p = subprocess.run(cmd, capture_output=True, text=True, env=x._tool_env())
    if p.returncode != 0:
        raise AssertionError(f'build failed ({p.returncode}): {p.stderr}')
    return p.stdout.strip()


def _make_fts_db(x, name, gold_rows, drop_classes=()):
    dst = x.base / name
    shutil.copyfile(x.base / 'source.sqlite', dst)
    conn = sqlite3.connect(dst)
    conn.execute(
        "CREATE VIRTUAL TABLE chunk_fts USING fts5("
        "path UNINDEXED, start_line UNINDEXED, end_line UNINDEXED, "
        "sha256 UNINDEXED, source_class UNINDEXED, doc_date UNINDEXED, "
        "heading, body, context, questions, "
        "tokenize='unicode61 remove_diacritics 2')"
    )
    inserted = 0
    for row in gold_rows:
        if row['class'] in drop_classes:
            continue
        dec = row['deciding'][0]
        rel_path = dec['path']
        start_line, end_line = dec['lines']
        sha = _sha256_file(ROOT / rel_path)
        conn.execute(
            'INSERT INTO chunk_fts VALUES (?,?,?,?,?,?,?,?,?,?)',
            (
                rel_path, start_line, end_line, sha, row['class'], '2026-01-01',
                row['question'], row['question'], row['question'], row['question'],
            ),
        )
        inserted += 1
    conn.executemany(
        'INSERT OR REPLACE INTO meta VALUES (?,?)',
        [
            ('fts_model', 'test-model'),
            ('fts_prompt_version', 'p1-test'),
            ('fts_rows', str(inserted)),
            ('fts_context_rows', str(inserted)),
        ],
    )
    conn.commit()
    conn.close()
    return dst


class BuildGateCases:
    schema = None

    def make_scratch(self):
        x = HARNESS.scratch(schema=self.schema)
        self.addCleanup(x.close)
        return x

    def manifest_bytes(self, x, ident):
        return (x.releases_path / ident / 'manifest.json').read_bytes()

    def current_bytes(self, x):
        return (x.releases_path / 'current.json').read_bytes()

    def write_json(self, x, name, obj):
        p = x.base / name
        p.write_text(json.dumps(obj, sort_keys=True), encoding='utf-8')
        return str(p)

    def test_build_gate_record_eval_once_then_refused_and_non_served_refused(self):
        x = self.make_scratch()
        base = _build_plain(x, built_at='2026-01-02T00:00:00Z')
        other = _build_plain(x, built_at='2026-01-03T00:00:00Z', parent=base)
        self.assertIsNone(x.manifest(base)['eval'])

        # Publish base without eval (bootstrap scenario: served release has no recorded eval).
        pub = x.run('publish', base)
        self.assertEqual(pub.returncode, 0, pub.stderr)
        self.assertEqual((x.pointer(), x.served()), (base, base))

        ev_path = self.write_json(x, 'ev_base.json', _make_eval_payload(0.8, 0.75, 0.7, defects=0, release=base))
        before_cur = self.current_bytes(x)
        before_man = self.manifest_bytes(x, base)

        # Usage errors: neither or both --eval and --gold.
        neither = x.run('record-eval', base)
        self.assertEqual(neither.returncode, 2)
        self.assertIn('release: usage:', neither.stderr)
        both = x.run('record-eval', base, '--eval', ev_path, '--gold', ev_path)
        self.assertEqual(both.returncode, 2)
        self.assertIn('release: usage:', both.stderr)

        # Incomplete eval refused before store call.
        inc_path = self.write_json(x, 'ev_incomplete.json', _make_eval_payload(0.8, None, 0.7, defects=0, release=base))
        inc = x.run('record-eval', base, '--eval', inc_path)
        self.assertEqual(inc.returncode, 2)
        self.assertIn('release: eval_incomplete:', inc.stderr)

        # Non-served (unproposed) release refused: real ont returns rule_reference_unavailable,
        # fake ont returns not_the_served_release.
        other_ev = self.write_json(x, 'ev_other.json', _make_eval_payload(0.8, 0.75, 0.7, defects=0, release=other))
        non_served = x.run('record-eval', other, '--eval', other_ev)
        self.assertEqual(non_served.returncode, 2)
        expected_code = 'rule_reference_unavailable' if self.schema else 'not_the_served_release'
        self.assertIn(f'release: {expected_code}:', non_served.stderr)

        # First record-eval succeeds without touching current.json or manifest.json.
        first = x.run('record-eval', base, '--eval', ev_path)
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(self.current_bytes(x), before_cur)
        self.assertEqual(self.manifest_bytes(x, base), before_man)
        self.assertIn('record_release_eval', x.applied())

        # Second record-eval on the same served release is refused eval_already_recorded.
        second = x.run('record-eval', base, '--eval', ev_path)
        self.assertEqual(second.returncode, 2)
        self.assertIn('release: eval_already_recorded:', second.stderr)
        self.assertEqual(self.current_bytes(x), before_cur)
        self.assertEqual(self.manifest_bytes(x, base), before_man)

    def test_build_gate_publish_eval_blocks_regression_and_passes_better_without_touching_manifest(self):
        x = self.make_scratch()
        base = _build_plain(x, built_at='2026-01-02T00:00:00Z')
        self.assertEqual(x.run('publish', base).returncode, 0)
        base_ev = self.write_json(x, 'ev_base.json', _make_eval_payload(0.8, 0.75, 0.7, defects=1, release=base))
        self.assertEqual(x.run('record-eval', base, '--eval', base_ev).returncode, 0)
        before_cur = self.current_bytes(x)

        cand_worse_cls = _build_plain(x, built_at='2026-01-03T00:00:00Z', parent=base)
        cand_worse_auth = _build_plain(x, built_at='2026-01-04T00:00:00Z', parent=base)
        cand_good = _build_plain(x, built_at='2026-01-05T00:00:00Z', parent=base)

        # Mutual exclusion on publish.
        both = x.run('publish', cand_good, '--eval', base_ev, '--gold', base_ev)
        self.assertEqual(both.returncode, 2)
        self.assertIn('release: usage:', both.stderr)
        self.assertEqual(self.current_bytes(x), before_cur)

        # Release mismatch in --eval refused eval_mismatch.
        mismatch = x.run('publish', cand_good, '--eval', base_ev)
        self.assertEqual(mismatch.returncode, 2)
        self.assertIn('release: eval_mismatch:', mismatch.stderr)
        self.assertEqual(self.current_bytes(x), before_cur)

        # Bad/unsealed --eval refused eval_failed.
        unsealed = self.write_json(x, 'ev_unsealed.json', _make_eval_payload(0.9, 0.9, 0.9, defects=0, misses=[]))
        bad = x.run('publish', cand_good, '--eval', unsealed)
        self.assertEqual(bad.returncode, 2)
        self.assertIn('release: eval_failed:', bad.stderr)
        self.assertEqual(self.current_bytes(x), before_cur)

        # Worse class score refused release_gate_failed with current.json unchanged.
        worse_cls_ev = self.write_json(x, 'ev_worse_cls.json', _make_eval_payload(0.79, 0.8, 0.8, defects=0, release=cand_worse_cls))
        r1 = x.run('publish', cand_worse_cls, '--eval', worse_cls_ev)
        self.assertEqual(r1.returncode, 2)
        self.assertIn('release: release_gate_failed:', r1.stderr)
        self.assertEqual((self.current_bytes(x), x.served()), (before_cur, base))

        # More authority_defects refused release_gate_failed with current.json unchanged.
        worse_auth_ev = self.write_json(x, 'ev_worse_auth.json', _make_eval_payload(0.9, 0.9, 0.9, defects=2, release=cand_worse_auth))
        r2 = x.run('publish', cand_worse_auth, '--eval', worse_auth_ev)
        self.assertEqual(r2.returncode, 2)
        self.assertIn('release: release_gate_failed:', r2.stderr)
        self.assertEqual((self.current_bytes(x), x.served()), (before_cur, base))

        # Equal/better candidate passes and publishes with manifest.json untouched.
        good_man_before = self.manifest_bytes(x, cand_good)
        good_ev = self.write_json(x, 'ev_good.json', _make_eval_payload(0.85, 0.75, 0.7, defects=1, release=cand_good))
        r3 = x.run('publish', cand_good, '--eval', good_ev)
        self.assertEqual(r3.returncode, 0, r3.stderr)
        self.assertEqual((x.pointer(), x.served()), (cand_good, cand_good))
        self.assertEqual(self.manifest_bytes(x, cand_good), good_man_before)
        self.assertIsNone(x.manifest(cand_good)['eval'])

    def test_build_gate_publish_gold_and_record_eval_gold(self):
        x = self.make_scratch()
        gold_rows = _sample_gold_rows()
        gold_path = x.base / 'sealed.jsonl'
        gold_path.write_text(''.join(json.dumps(r, sort_keys=True) + '\n' for r in gold_rows), encoding='utf-8')

        db_good = _make_fts_db(x, 'fts_good.sqlite', gold_rows)
        db_worse = _make_fts_db(x, 'fts_worse.sqlite', gold_rows, drop_classes=('documentation',))

        base = _build_plain(x, db_path=db_good, built_at='2026-01-02T00:00:00Z')
        worse = _build_plain(x, db_path=db_worse, built_at='2026-01-03T00:00:00Z', parent=base)
        better = _build_plain(x, db_path=db_good, built_at='2026-01-04T00:00:00Z', parent=base)

        # Publish base without eval, then bootstrap via record-eval --gold.
        self.assertEqual(x.run('publish', base).returncode, 0)
        base_cur = self.current_bytes(x)
        base_man = self.manifest_bytes(x, base)
        rec1 = x.run('record-eval', base, '--gold', str(gold_path))
        self.assertEqual(rec1.returncode, 0, rec1.stderr)
        self.assertEqual((self.current_bytes(x), self.manifest_bytes(x, base)), (base_cur, base_man))
        rec2 = x.run('record-eval', base, '--gold', str(gold_path))
        self.assertEqual(rec2.returncode, 2)
        self.assertIn('release: eval_already_recorded:', rec2.stderr)

        # Bad gold file refused eval_failed with current.json unchanged.
        bad_gold = x.base / 'bad_gold.jsonl'
        bad_gold.write_text('not json\n', encoding='utf-8')
        bad_res = x.run('publish', worse, '--gold', str(bad_gold))
        self.assertEqual(bad_res.returncode, 2)
        self.assertIn('release: eval_failed:', bad_res.stderr)
        self.assertEqual(self.current_bytes(x), base_cur)

        # Worse candidate evaluated via --gold is refused release_gate_failed; current.json and manifest.json unchanged.
        worse_man = self.manifest_bytes(x, worse)
        r_worse = x.run('publish', worse, '--gold', str(gold_path))
        self.assertEqual(r_worse.returncode, 2, r_worse.stderr)
        self.assertIn('release: release_gate_failed:', r_worse.stderr)
        self.assertEqual((self.current_bytes(x), x.served()), (base_cur, base))
        self.assertEqual(self.manifest_bytes(x, worse), worse_man)

        # Equal/better candidate evaluated via --gold passes and publishes with manifest.json untouched.
        better_man = self.manifest_bytes(x, better)
        r_better = x.run('publish', better, '--gold', str(gold_path))
        self.assertEqual(r_better.returncode, 0, r_better.stderr)
        self.assertEqual((x.pointer(), x.served()), (better, better))
        self.assertEqual(self.manifest_bytes(x, better), better_man)
        self.assertIsNone(x.manifest(better)['eval'])

    def test_build_gate_ruling_reissue_after_record_eval_and_publish_eval(self):
        x = self.make_scratch()
        item = x.items[0]
        base = _build_plain(x, built_at='2026-01-02T00:00:00Z')
        self.assertEqual(x.run('publish', base).returncode, 0)
        base_ev = self.write_json(x, 'ev_base.json', _make_eval_payload(0.8, 0.75, 0.7, defects=0, release=base))
        self.assertEqual(x.run('record-eval', base, '--eval', base_ev).returncode, 0)

        # Withdraw after record-eval reissues and publishes by carrying parent's store scores.
        w = x.run('withdraw', item, '--reason', 'w')
        self.assertEqual(w.returncode, 0, w.stderr)
        withdrawn_id = x.pointer()
        self.assertNotEqual(withdrawn_id, base)
        self.assertEqual(x.served(), withdrawn_id)
        self.assertEqual([r['item'] for r in x.manifest(withdrawn_id)['withdrawn']], [item])
        self.assertIsNone(x.manifest(withdrawn_id)['eval'])
        self.assertEqual(x.status()['rulings_unserved'], [])

        # Restore after withdraw also reissues and publishes.
        rst = x.run('restore', item, '--reason', 'undo')
        self.assertEqual(rst.returncode, 0, rst.stderr)
        restored_id = x.pointer()
        self.assertNotEqual(restored_id, withdrawn_id)
        self.assertEqual(x.served(), restored_id)
        self.assertEqual(x.manifest(restored_id)['withdrawn'], [])
        self.assertEqual(x.status()['rulings_unserved'], [])

        # Publish a new candidate via --eval, record an open withdrawal, then reissue + publish without flags (R37).
        cand = _build_plain(x, built_at='2026-01-03T00:00:00Z', parent=restored_id)
        cand_ev = self.write_json(x, 'ev_cand.json', _make_eval_payload(0.85, 0.8, 0.75, defects=0, release=cand))
        self.assertEqual(x.run('publish', cand, '--eval', cand_ev).returncode, 0)
        self.assertNotEqual(x.run('withdraw', item, '--reason', 'w2', crash='withdraw_publication:after').returncode, 0)
        reissued = x.run('reissue')
        self.assertEqual(reissued.returncode, 0, reissued.stderr)
        reissued_id = reissued.stdout.strip()
        pub_reissued = x.run('publish', reissued_id)
        self.assertEqual(pub_reissued.returncode, 0, pub_reissued.stderr)
        self.assertEqual((x.pointer(), x.served()), (reissued_id, reissued_id))
        self.assertEqual(x.status()['rulings_unserved'], [])

        # A non-reissue candidate (different built_at) without --eval/--gold is still blocked by release_gate.
        self.assertEqual(x.run('restore', item, '--reason', 'undo2').returncode, 0)
        cur_id = x.pointer()
        unscored = _build_plain(x, built_at='2026-01-04T00:00:00Z', parent=cur_id)
        before_cur = self.current_bytes(x)
        blocked = x.run('publish', unscored)
        self.assertEqual(blocked.returncode, 2)
        self.assertIn('release: release_gate_failed:', blocked.stderr)
        self.assertEqual((self.current_bytes(x), x.served()), (before_cur, cur_id))


class FakeOntBuildGateTest(BuildGateCases, unittest.TestCase):
    schema = None


@unittest.skipUnless(os.environ.get('CORPUS_ONT_SCHEMA'), 'CORPUS_ONT_SCHEMA is not set')
class RealOntBuildGateTest(BuildGateCases, unittest.TestCase):
    @property
    def schema(self):
        return os.environ['CORPUS_ONT_SCHEMA']


if __name__ == '__main__':
    unittest.main()
