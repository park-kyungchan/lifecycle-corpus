import contextlib
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import subprocess
import tempfile
import time
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / 'tools/release.py'
HEX = re.compile(r'[0-9a-f]{16}\Z')


def load_release():
    spec = importlib.util.spec_from_file_location('release_hardening_under_test', SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReleaseHardeningTest(unittest.TestCase):
    """specs/corpus.md R25 to R28: the hardening of tools/release.py."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.root = base / 'corpus'
        (self.root / 'tools').mkdir(parents=True)
        (self.root / 'docs').mkdir()
        (self.root / 'tools/build_embeddings.py').write_text(
            'VALID_ROOTS=("docs",)\n'
            'def discover_files(root, roots):\n'
            '    return [("docs", "docs/a.md", {}, {}), ("docs", "docs/b.md", {}, {})]\n')
        (self.root / 'docs/a.md').write_text('a\n')
        (self.root / 'docs/b.md').write_text('b\n')
        self.sha_a = hashlib.sha256(b'a\n').hexdigest()
        self.sha_b = hashlib.sha256(b'b\n').hexdigest()
        (self.root / 'SHA256SUMS').write_text(f'{self.sha_a}  ./docs/a.md\n{self.sha_b}  ./docs/b.md\n')
        for args in (('init', '-q'), ('config', 'user.name', 'Test'), ('config', 'user.email', 'test@example.invalid'),
                     ('add', '.'), ('commit', '-qm', 'fixture')):
            subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True)
        self.db = base / 'source.sqlite'
        self.out = base / 'releases'
        with contextlib.closing(sqlite3.connect(self.db)) as conn:
            conn.executescript('CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT); '
                               'CREATE TABLE files(path TEXT,root TEXT,sha256 TEXT); '
                               'CREATE TABLE chunks(path TEXT,source_class TEXT);')
            conn.executemany('INSERT INTO meta VALUES (?,?)', [('model', 'model'), ('dim', '3'), ('dtype', 'float16'),
                                                              ('schema_version', '1'), ('updated_at', '2026-01-01T00:00:00Z')])
            # docs/a.md is indexed at its committed bytes; docs/b.md is indexed stale.
            conn.execute('INSERT INTO files VALUES (?,?,?)', ('docs/a.md', 'docs', self.sha_a))
            conn.execute('INSERT INTO files VALUES (?,?,?)', ('docs/b.md', 'docs', hashlib.sha256(b'old b\n').hexdigest()))
            conn.execute('INSERT INTO chunks VALUES (?,?)', ('docs/a.md', 'docs'))
            conn.commit()

    def build_cmd(self, *extra):
        return ['python3', '-I', '-B', str(SCRIPT), 'build', '--index', str(self.db), '--out', str(self.out),
                '--corpus', str(self.root), *map(str, extra)]

    def run_cli(self, *args, code=0, **kw):
        p = subprocess.run(['python3', '-I', '-B', str(SCRIPT), *map(str, args)], capture_output=True, text=True, **kw)
        self.assertEqual(code, p.returncode, p.stdout + p.stderr)
        return p

    def build(self, *extra, **kw):
        p = subprocess.run(self.build_cmd(*extra), capture_output=True, text=True, **kw)
        self.assertEqual(0, p.returncode, p.stdout + p.stderr)
        ident = p.stdout.strip()
        self.assertRegex(ident, HEX)
        return ident

    def verify(self, ident, code=0):
        return self.run_cli('verify', self.out / ident, '--corpus', self.root, code=code)

    def releases(self):
        return sorted(p.name for p in self.out.iterdir() if HEX.fullmatch(p.name))

    # R26
    def test_hardening_verify_reads_the_working_bytes_of_indexed_files(self):
        ident = self.build()
        manifest = json.loads((self.out / ident / 'manifest.json').read_text())
        self.assertEqual(['docs/b.md'], manifest['coverage']['stale'])
        self.assertIn('verify: file_digests ok', self.verify(ident).stdout)
        # The checksum list still names the old digest; the working bytes differ.
        (self.root / 'docs/a.md').write_text('damaged\n')
        out = self.verify(ident, 1).stdout
        self.assertIn('verify: file_digests FAILED invalid', out)
        self.assertIn('verify: sums_sha256 ok', out)
        (self.root / 'docs/a.md').write_text('a\n')
        self.verify(ident)
        # A stale file is held to its line of the checksum list.
        (self.root / 'docs/b.md').write_text('old b\n')
        self.assertIn('verify: file_digests FAILED invalid', self.verify(ident, 1).stdout)
        (self.root / 'docs/b.md').unlink()
        self.assertIn('verify: file_digests FAILED invalid', self.verify(ident, 1).stdout)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '--', 'docs/b.md'], check=True)
        self.verify(ident)

    # R25
    def test_hardening_build_refuses_an_existing_release_that_fails_verify(self):
        ident = self.build()
        index = self.out / ident / 'index.sqlite'
        os.chmod(index, 0o644)
        with index.open('r+b') as f:
            f.seek(100); b = f.read(1); f.seek(100); f.write(bytes([b[0] ^ 1]))
        p = subprocess.run(self.build_cmd(), capture_output=True, text=True)
        self.assertEqual(2, p.returncode, p.stdout + p.stderr)
        self.assertEqual('', p.stdout)
        self.assertIn(f'release: release_damaged: {ident}', p.stderr)
        self.assertIn('index_sha256', p.stderr)
        self.assertEqual([ident], self.releases())
        self.assertEqual([], [p.name for p in self.out.glob('.release-*')])
        # A damaged manifest is refused the same way.
        other = self.build('--built-at', '2026-02-01T00:00:00Z')
        manifest = self.out / other / 'manifest.json'
        os.chmod(manifest, 0o644)
        manifest.write_bytes(manifest.read_bytes().replace(b'"schema":1', b'"schema":2'))
        p = subprocess.run(self.build_cmd('--built-at', '2026-02-01T00:00:00Z'), capture_output=True, text=True)
        self.assertEqual((2, ''), (p.returncode, p.stdout), p.stderr)
        self.assertIn(f'release: release_damaged: {other}', p.stderr)

    # R25
    def test_hardening_concurrent_builds_wait_and_keep_each_others_work(self):
        self.out.mkdir()
        live = self.out / '.release-live'
        live.mkdir()
        (live / 'index.sqlite').write_bytes(b'another build at work')
        fd = os.open(self.out / '.build.lock', os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            proc = subprocess.Popen(self.build_cmd(), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            self.addCleanup(proc.kill)
            time.sleep(1.5)
            self.assertIsNone(proc.poll())
            self.assertTrue((live / 'index.sqlite').exists())
            self.assertEqual([], self.releases())
        finally:
            os.close(fd)
        stdout, stderr = proc.communicate(timeout=120)
        self.assertEqual(0, proc.returncode, stderr)
        ident = stdout.strip()
        self.assertEqual([ident], self.releases())
        # Once the other holder is gone its directory is abandoned and removed.
        self.assertFalse(live.exists())
        self.verify(ident)

    # R25
    def test_hardening_simultaneous_builds_each_end_in_a_release(self):
        times = ['2026-03-01T00:00:00Z', '2026-03-02T00:00:00Z', '2026-03-01T00:00:00Z', '2026-03-03T00:00:00Z']
        procs = [subprocess.Popen(self.build_cmd('--built-at', t), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                 for t in times]
        results = []
        for proc in procs:
            stdout, stderr = proc.communicate(timeout=120)
            results.append((proc.returncode, stdout.strip(), stderr))
        self.assertEqual([0] * 4, [r[0] for r in results], results)
        ids = [r[1] for r in results]
        self.assertEqual(ids[0], ids[2])
        self.assertEqual(sorted(set(ids)), self.releases())
        self.assertEqual([], [p.name for p in self.out.glob('.release-*')])
        for ident in set(ids):
            self.verify(ident)

    # R28
    def test_hardening_modes_let_another_account_read_the_release(self):
        ident = self.build(umask=0o077)
        directory = self.out / ident
        mode = lambda p: stat.S_IMODE(p.stat().st_mode)
        self.assertEqual(0o755, mode(self.out))
        self.assertEqual(0o755, mode(directory))
        self.assertEqual(0o444, mode(directory / 'index.sqlite'))
        self.assertEqual(0o444, mode(directory / 'manifest.json'))
        self.run_cli('switch', self.out, ident, '--corpus', self.root, umask=0o077)
        self.assertEqual(0o644, mode(self.out / 'current.json'))
        rows = Path(self.tmp.name) / 'rulings'
        rows.write_text(json.dumps({'item': None, 'path': 'docs/a.md', 'ruling': 'withdraw', 'reason': 'test'}) + '\n')
        two = self.run_cli('reissue', self.out, '--rulings', rows, '--corpus', self.root, umask=0o077).stdout.strip()
        self.assertEqual((0o755, 0o444, 0o444), (mode(self.out / two), mode(self.out / two / 'index.sqlite'),
                                                 mode(self.out / two / 'manifest.json')))
        # An existing release is answered, not rewritten.
        os.chmod(directory, 0o750)
        self.assertEqual(ident, self.build())
        self.assertEqual(0o750, mode(directory))

    # R27
    def test_hardening_pointer_is_synced_and_a_killed_switch_is_cleaned(self):
        ident = self.build()
        two = self.build('--built-at', '2026-04-01T00:00:00Z')
        left = self.out / '.current-killed'
        left.write_bytes(b'{"release_id":')
        self.run_cli('switch', self.out, ident, '--corpus', self.root)
        self.assertFalse(left.exists())
        self.assertEqual(ident, json.loads((self.out / 'current.json').read_text())['release_id'])
        # A switch to the served release also removes a left temporary file.
        left.write_bytes(b'')
        self.run_cli('switch', self.out, ident, '--corpus', self.root)
        self.assertFalse(left.exists())
        left.write_bytes(b'')
        self.run_cli('switch', self.out, two, '--corpus', self.root)
        self.run_cli('rollback', self.out, '--corpus', self.root)
        self.assertFalse(left.exists())
        self.assertEqual([], [p.name for p in self.out.glob('.current-*')])
        self.assertEqual(ident, json.loads((self.out / 'current.json').read_text())['release_id'])
        # In process: the temporary file is synced before the rename, the directory after.
        release = load_release()
        events = []
        real_fsync, real_replace = os.fsync, os.replace
        def fsync(fd):
            events.append(('fsync', 'dir' if stat.S_ISDIR(os.fstat(fd).st_mode) else 'file'))
            return real_fsync(fd)
        def replace(src, dst):
            events.append(('replace', Path(src).name.startswith('.current-'), Path(dst).name))
            return real_replace(src, dst)
        with mock.patch.object(release.os, 'fsync', side_effect=fsync), mock.patch.object(release.os, 'replace', side_effect=replace):
            release.write_pointer(self.out, two, None)
        self.assertEqual([('fsync', 'file'), ('replace', True, 'current.json'), ('fsync', 'dir')], events)
        self.assertEqual(two, json.loads((self.out / 'current.json').read_text())['release_id'])
        self.assertEqual(0o644, stat.S_IMODE((self.out / 'current.json').stat().st_mode))


if __name__ == '__main__':
    unittest.main()
