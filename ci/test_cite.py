"""Citation contract on invented, isolated corpus histories."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parent.parent / 'tools/cite.py'


class CiteTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.put('area/doc.md', 'before\n target  words\nafter\n')
        self.git('init', '-q')
        self.git('config', 'user.email', 'fixture@example.invalid')
        self.git('config', 'user.name', 'Fixture')
        self.commit('2026-01-01T12:00:00Z')
        self.old = hashlib.sha256((self.root / 'area/doc.md').read_bytes()).hexdigest()[:12]

    def put(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding='utf-8')

    def git(self, *args, env=None):
        return subprocess.run(['/usr/bin/git', '-C', str(self.root), *args], check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env).stdout

    def commit(self, date):
        self.git('add', '.')
        env = dict(os.environ, GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
        self.git('commit', '-qm', 'fixture', env=env)

    def run_cite(self, *args):
        index = self.root / '.git/index'
        before = (index.read_bytes(), index.stat().st_mtime_ns)
        result = subprocess.run([sys.executable, '-I', '-B', str(TOOL), '--corpus', str(self.root), *args],
                                capture_output=True, text=True)
        self.assertEqual(before, (index.read_bytes(), index.stat().st_mtime_ns))
        return result

    def test_pin_atomic_exact_and_unpinned(self):
        pin = self.run_cite('pin', 'area/doc.md:2')
        self.assertEqual(pin.stdout, f'area/doc.md:2-2@{self.old}\n')
        self.assertEqual(self.run_cite('resolve', pin.stdout.strip()).stdout, pin.stdout.strip() + ' exact\n')
        self.assertEqual(self.run_cite('resolve', 'area/doc.md:2').stdout, 'area/doc.md:2 unpinned\n')
        bad = self.run_cite('pin', 'area/doc.md:1', 'area/doc.md:99')
        self.assertEqual((bad.returncode, bad.stdout), (2, ''))

    def test_history_moved_changed_ambiguous_and_as_of(self):
        self.put('area/doc.md', 'extra\nbefore\ntarget words\nafter\n')
        self.commit('2026-01-03T12:00:00Z')
        citation = f'area/doc.md:2@{self.old}'
        result = self.run_cite('resolve', citation, '--as-of', '2026-01-01')
        self.assertEqual(result.returncode, 1)
        self.assertIn(' moved area/doc.md:3-3@', result.stdout)
        self.assertIn(' moved ', self.run_cite('resolve', '--as-of', '2026-01-01', 'area/doc.md:2').stdout)
        self.put('area/doc.md', 'target words\ntarget words\n')
        self.assertIn('changed ambiguous 2', self.run_cite('resolve', citation).stdout)
        self.put('area/doc.md', 'different\n')
        self.assertTrue(self.run_cite('resolve', citation).stdout.endswith(' changed\n'))
        self.assertIn('lines outside the revision', self.run_cite('resolve', f'area/doc.md:99@{self.old}').stdout)
        self.assertIn('no revision with that digest', self.run_cite('resolve', 'area/doc.md:1@000000000000').stdout)

    def test_former_superseded_and_absent_history(self):
        self.put('area/new.md', 'before\n target  words\nafter\n')
        (self.root / 'area/doc.md').unlink()
        self.put('area/index/manifest.jsonl', json.dumps({'path': 'area/new.md', 'former': ['area/doc.md']}) + '\n')
        citation = f'area/doc.md:2@{self.old}'
        self.assertIn(f'exact area/new.md:2-2@{self.old}', self.run_cite('resolve', citation).stdout)
        self.put('area/new.md', 'new\n target words\n')
        self.put(f'area/raw/superseded/new@{self.old}.md', 'before\n target  words\nafter\n')
        self.assertIn(' moved area/new.md:2-2@', self.run_cite('resolve', citation).stdout)

    def test_scan_json_counts_prefixes_and_unpinned_invalid_lines(self):
        self.put('input.txt', f'/outside/reference-docs/area/doc.md:2 and area/doc.md:99 and area/doc.md:2@{self.old}ffff unknown/missing.md:1\n')
        result = self.run_cite('check', '--json', str(self.root / 'input.txt'))
        obj = json.loads(result.stdout)
        self.assertEqual((result.returncode, obj['citations'], obj['exact'], obj['unpinned'], obj['unresolved']), (1, 3, 1, 1, 1))
        self.assertEqual(obj['rows'][0]['citation'], 'area/doc.md:2')
        self.assertEqual(obj['rows'][2]['citation'], f'area/doc.md:2@{self.old}')
        result = self.run_cite('check', str(self.root / 'input.txt'))
        self.assertTrue(result.stdout.endswith('citations: 1 files, 3 citations, 1 exact, 0 moved, 0 changed, 1 unresolved, 1 unpinned\n'))

    def test_former_exact_without_git(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'area/index').mkdir(parents=True)
            data = b'keep\nsame text\n'
            (root / 'area/new.md').write_bytes(data)
            (root / 'area/index/manifest.jsonl').write_text(json.dumps(
                {'path': 'area/new.md', 'former': ['area/old.md']}) + '\n')
            pin = hashlib.sha256(data).hexdigest()[:12]
            citation = f'area/old.md:2-2@{pin}'
            r = subprocess.run([sys.executable, '-I', '-B', str(TOOL), '--corpus', tmp,
                                'resolve', citation], capture_output=True, text=True)
            self.assertEqual((r.returncode, r.stdout),
                             (0, f'{citation} exact area/new.md:2-2@{pin}\n'))

    def test_long_pin_arguments(self):
        citation = f'area/doc.md:2@{self.old}abcd'
        resolved = self.run_cite('resolve', citation)
        self.assertEqual((resolved.returncode, resolved.stdout), (0, citation + ' exact\n'))
        pinned = self.run_cite('pin', citation)
        self.assertEqual((pinned.returncode, pinned.stdout), (0, f'area/doc.md:2-2@{self.old}\n'))

    def test_side_branch_revision_in_history(self):
        self.git('checkout', '-qb', 'side')
        self.put('area/doc.md', 'before\n target  words\nafter\nside\n')
        side_pin = hashlib.sha256((self.root / 'area/doc.md').read_bytes()).hexdigest()[:12]
        self.commit('2026-01-02T12:00:00Z')
        self.put('area/doc.md', 'before\n target  words\nafter\n')
        self.commit('2026-01-03T12:00:00Z')
        self.git('checkout', '-q', '-')
        self.put('area/other.md', 'main\n')
        self.commit('2026-01-04T12:00:00Z')
        self.git('merge', '--no-ff', '-qm', 'merge', 'side')
        result = self.run_cite('resolve', f'area/doc.md:3@{side_pin}')
        self.assertEqual(result.returncode, 1)
        self.assertIn(' moved area/doc.md:3-3@', result.stdout)

    def test_no_git_and_gone(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'area').mkdir()
            (root / 'area/doc.md').write_text('present\n')
            r = subprocess.run([sys.executable, '-I', '-B', str(TOOL), '--corpus', tmp, 'resolve',
                                'area/doc.md:1@000000000000'], capture_output=True, text=True)
            self.assertIn('unresolved history not available', r.stdout)
        (self.root / 'area/doc.md').unlink()
        self.assertIn('unresolved path gone', self.run_cite('resolve', f'area/doc.md:1@{self.old}').stdout)


if __name__ == '__main__':
    unittest.main()
