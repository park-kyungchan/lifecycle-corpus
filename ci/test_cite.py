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

# A scratch Ontology store in the style of the fake ont of ci/test_ont_release.py: the
# search and record_citation calls tools/cite.py makes, the state in one JSON file.
FAKE_ONT = r'''
import json
import os
from pathlib import Path
import sys


def out(obj):
    print(json.dumps(obj, sort_keys=True))
    return 0 if obj.get('status') == 'ok' else 2


def main():
    args = sys.argv[1:]
    store = Path(args[args.index('--sql-store') + 1])
    client = args[args.index('--client') + 1] if '--client' in args else None
    pos = [a for i, a in enumerate(args) if a not in ('--sql-store', '--client')
           and (i == 0 or args[i - 1] not in ('--sql-store', '--client'))]
    if os.environ.get('ONT_ROLE') or os.environ.get('ONT_AGENT'):
        return out({'status': 'refused', 'code': 'role_in_environment', 'rule': 'ONT_ROLE and ONT_AGENT unset'})
    state_file = store / 'fake_store.json'
    state = json.loads(state_file.read_text(encoding='utf-8'))
    ns = state['namespace']
    body = json.loads(sys.stdin.read() or '{}')
    if pos == ['search']:
        kind = {'publication': 'publications', 'citation': 'citations'}.get(body.get('object_type'))
        if kind is None:
            return out({'status': 'refused', 'code': 'unavailable', 'rule': 'unknown object type'})
        objs = [{'id': {'object_type': body['object_type'], 'namespace': ns, 'native_key': k},
                 'head': {'fields': {f: {'value': v} for f, v in sorted(props.items())}}}
                for k, props in sorted(state[kind].items())][:body.get('limit') or 1000]
        return out({'status': 'ok', 'result': {'objects': objs, 'continuation': None}})
    if pos == ['action', 'apply'] and body.get('action_type') == 'record_citation':
        if client != 'corpus-release' or body.get('role') != 'corpus_intake':
            return out({'status': 'refused', 'code': 'not_granted', 'rule': 'client or role'})
        params = body['parameters']
        digest = json.dumps(params, sort_keys=True)
        prev = state['requests'].get(body.get('request_id'))
        if prev is not None:
            if prev != digest:
                return out({'status': 'refused', 'code': 'request_id_reused', 'rule': 'request_id reused'})
            return out({'status': 'ok', 'already_applied': True})
        key = params['citation']['native_key']
        if key in state['citations']:
            return out({'status': 'refused', 'code': 'duplicate_key', 'rule': key})
        rec = {f: params[f] for f in ('pinned', 'quote_sha256', 'citing_file', 'citing_commit', 'last_verdict')}
        if 'publication' in params:
            if params['publication']['native_key'] not in state['publications']:
                return out({'status': 'refused', 'code': 'submission_criteria', 'rule': 'publication not found'})
            rec['publication'] = params['publication']['native_key']
        state['citations'][key] = rec
        state['requests'][body['request_id']] = digest
        state_file.write_text(json.dumps(state, sort_keys=True), encoding='utf-8')
        return out({'status': 'ok', 'already_applied': False})
    return out({'status': 'refused', 'code': 'invalid_argument', 'rule': 'unsupported command'})


sys.exit(main())
'''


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

    def run_cite(self, *args, env=None):
        index = self.root / '.git/index'
        before = (index.read_bytes(), index.stat().st_mtime_ns)
        result = subprocess.run([sys.executable, '-I', '-B', str(TOOL), '--corpus', str(self.root), *args],
                                capture_output=True, text=True, env=env)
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

    def scratch_store(self, citations=None):
        """A committed file citing two ranges of one publication with identical text on one line,
        and a scratch store (CORPUS_STORE) behind a fake ont."""
        self.put('area/twice.md', 'alpha\nsame text\nbeta\nsame text\n')
        self.put('area/index/items.jsonl', json.dumps({'item': 'item-twice', 'path': 'area/twice.md'}) + '\n')
        pin = hashlib.sha256((self.root / 'area/twice.md').read_bytes()).hexdigest()[:12]
        self.ranges = [f'area/twice.md:2-2@{pin}', f'area/twice.md:4-4@{pin}']
        self.put('notes/design.md', f'Both {self.ranges[0]} and {self.ranges[1]} say it.\n')
        self.commit('2026-01-02T12:00:00Z')
        self.citing_commit = self.git('rev-parse', 'HEAD').decode('ascii').strip()
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        store = self.store = Path(scratch.name)
        (store / 'fake_store.json').write_text(json.dumps({
            'namespace': {'instance': 'scratch', 'account': 'test'},
            'publications': {'item-twice': {'path': 'area/twice.md'}},
            'citations': citations or {},
            'requests': {},
        }), encoding='utf-8')
        ont = store / 'fake-ont'
        ont.write_text(f'#!{sys.executable}\n' + FAKE_ONT, encoding='utf-8')
        os.chmod(ont, 0o755)
        return dict(os.environ, ONT=str(ont), CORPUS_STORE=str(store), ONT_ROLE='unset me', ONT_AGENT='unset me')

    def stored(self):
        return json.loads((self.store / 'fake_store.json').read_text(encoding='utf-8'))['citations']

    def record(self, env):
        result = self.run_cite('check', '--record', str(self.root / 'notes/design.md'), env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.splitlines()[-1]

    def test_record_identical_ranges_on_one_line_are_two_citations(self):
        # R36: the key of a recorded citation includes its pinned range; a rerun records nothing new.
        env = self.scratch_store()
        self.assertEqual(self.record(env), 'citations: 1 files, 2 citations, 2 exact, 0 moved, 0 changed, '
                         '0 unresolved, 0 unpinned; recorded: 2 applied, 0 already_applied, 0 skipped')
        stored = self.stored()
        self.assertEqual(sorted(c['pinned'] for c in stored.values()), self.ranges)
        self.assertEqual(len({c['quote_sha256'] for c in stored.values()}), 1)
        self.assertEqual({(c['citing_file'], c['citing_commit'], c['publication'], c['last_verdict'])
                          for c in stored.values()},
                         {('notes/design.md', self.citing_commit, 'item-twice', 'exact')})
        quote = hashlib.sha256(b'same text\n').hexdigest()
        for key, c in stored.items():
            members = {'citing_file': 'notes/design.md', 'citing_commit': self.citing_commit,
                       'quote_sha256': quote, 'publication': 'item-twice', 'verdict': 'exact', 'line': 1,
                       'pinned': c['pinned']}
            canonical = json.dumps(members, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
            self.assertEqual(key, hashlib.sha256(canonical.encode('utf-8')).hexdigest()[:32])
        self.assertEqual(self.record(env), 'citations: 1 files, 2 citations, 2 exact, 0 moved, 0 changed, '
                         '0 unresolved, 0 unpinned; recorded: 0 applied, 2 already_applied, 0 skipped')
        self.assertEqual(self.stored(), stored)
        offline = self.run_cite('check', str(self.root / 'notes/design.md'), env=env)
        self.assertEqual((offline.returncode, offline.stdout.splitlines()[-1]),
                         (0, 'citations: 1 files, 2 citations, 2 exact, 0 moved, 0 changed, 0 unresolved, 0 unpinned'))
        self.assertEqual(self.stored(), stored)

    def test_record_identical_ranges_keeps_a_citation_stored_under_the_earlier_key(self):
        # R36: a citation stored under the key without the pinned range, with the row's pinned value,
        # is already_applied; the other range of the same text gets its own object.
        quote = hashlib.sha256(b'same text\n').hexdigest()
        env = self.scratch_store()
        members = {'citing_file': 'notes/design.md', 'citing_commit': self.citing_commit, 'quote_sha256': quote,
                   'publication': 'item-twice', 'verdict': 'exact', 'line': 1}
        canonical = json.dumps(members, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
        earlier = hashlib.sha256(canonical.encode('utf-8')).hexdigest()[:32]
        state_file = self.store / 'fake_store.json'
        state = json.loads(state_file.read_text(encoding='utf-8'))
        state['citations'][earlier] = {'pinned': self.ranges[0], 'quote_sha256': quote,
                                       'citing_file': 'notes/design.md', 'citing_commit': self.citing_commit,
                                       'last_verdict': 'exact', 'publication': 'item-twice'}
        state_file.write_text(json.dumps(state), encoding='utf-8')
        self.assertTrue(self.record(env).endswith('; recorded: 1 applied, 1 already_applied, 0 skipped'))
        stored = self.stored()
        self.assertEqual(sorted(c['pinned'] for c in stored.values()), self.ranges)
        self.assertEqual(stored[earlier]['pinned'], self.ranges[0])
        self.assertTrue(self.record(env).endswith('; recorded: 0 applied, 2 already_applied, 0 skipped'))
        self.assertEqual(self.stored(), stored)


if __name__ == '__main__':
    unittest.main()
