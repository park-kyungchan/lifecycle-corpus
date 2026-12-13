import hashlib
import importlib.util
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / 'tools/release.py'

class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'corpus'; self.root.mkdir()
        (self.root / 'tools').mkdir(); (self.root / 'docs').mkdir()
        (self.root / 'tools/build_embeddings.py').write_text('VALID_ROOTS=("docs",)\ndef discover_files(root, roots):\n    return [("docs", "docs/a.md", {}, {}), ("docs", "docs/b.md", {}, {})]\n')
        (self.root / 'docs/a.md').write_text('a\n'); (self.root / 'docs/b.md').write_text('b\n')
        self.sha = hashlib.sha256(b'a\n').hexdigest()
        (self.root / 'SHA256SUMS').write_text(self.sha + '  ./docs/a.md\n' + hashlib.sha256(b'b\n').hexdigest() + '  ./docs/b.md\n')
        self.git('init', '-q'); self.git('config', 'user.name', 'Test'); self.git('config', 'user.email', 'test@example.invalid'); self.git('add', '.'); self.git('commit', '-qm', 'fixture')
        self.db = Path(self.tmp.name) / 'source.sqlite'; self.out = Path(self.tmp.name) / 'releases'
        self.conn = sqlite3.connect(self.db); self.addCleanup(self.conn.close)
        self.conn.executescript('PRAGMA journal_mode=WAL; CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT); CREATE TABLE files(path TEXT,root TEXT,sha256 TEXT); CREATE TABLE chunks(path TEXT,source_class TEXT);')
        self.conn.executemany('INSERT INTO meta VALUES (?,?)', [('model','model'),('dim','3'),('dtype','float16'),('schema_version','1'),('updated_at','2026-01-01T00:00:00Z')])
        self.conn.execute('INSERT INTO files VALUES (?,?,?)', ('docs/a.md','docs',self.sha)); self.conn.execute('INSERT INTO chunks VALUES (?,?)', ('docs/a.md','docs')); self.conn.commit()
    def git(self, *args):
        subprocess.run(['git','-C',str(self.root),*args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    def run_cli(self, *args, code=0):
        p = subprocess.run(['python3','-I','-B',str(SCRIPT),*map(str,args)], capture_output=True, text=True)
        self.assertEqual(code, p.returncode, p.stdout + p.stderr)
        return p
    def build(self, *extra):
        return self.run_cli('build','--index',self.db,'--out',self.out,'--corpus',self.root,*extra).stdout.strip()
    def verify(self, ident, code=0):
        return self.run_cli('verify',self.out / ident,'--corpus',self.root,code=code)
    def test_build_snapshot_repeat_and_verify(self):
        ident = self.build(); directory = self.out / ident
        manifest = json.loads((directory / 'manifest.json').read_text())
        self.assertEqual(['docs/b.md'], manifest['coverage']['unindexed'])
        self.assertEqual({'docs': 1}, manifest['counts']['by_class'])
        before = [(p.read_bytes(), p.stat().st_mtime_ns) for p in (directory/'manifest.json', directory/'index.sqlite')]
        self.assertEqual(ident, self.build())
        self.assertEqual(before, [(p.read_bytes(), p.stat().st_mtime_ns) for p in (directory/'manifest.json', directory/'index.sqlite')])
        self.verify(ident)
        self.assertEqual({'manifest.json','index.sqlite'}, {p.name for p in directory.iterdir()})
        os.chmod(directory/'index.sqlite', 0o644)
        with (directory/'index.sqlite').open('r+b') as f:
            f.seek(100); b = f.read(1); f.seek(100); f.write(bytes([b[0] ^ 1]))
        self.assertIn('verify: index_sha256 FAILED', self.verify(ident, 1).stdout)
    def test_manifest_describes_backup_when_source_changes_during_build(self):
        spec = importlib.util.spec_from_file_location('release_under_test', SCRIPT)
        release = importlib.util.module_from_spec(spec); spec.loader.exec_module(release)
        original_git = release.git
        def git_with_writer(root, *args):
            if args[0] == 'ls-files':
                self.conn.execute('INSERT INTO chunks VALUES (?,?)', ('docs/a.md', 'new'))
                self.conn.execute("UPDATE meta SET value='2026-01-02T00:00:00Z' WHERE key='updated_at'")
                self.conn.commit()
            return original_git(root, *args)
        args = argparse.Namespace(corpus=self.root, index=self.db, out=self.out, built_at=None,
                                  eval=None, parent=None, rulings=None)
        output = io.StringIO()
        with mock.patch.object(release, 'git', side_effect=git_with_writer), contextlib.redirect_stdout(output):
            release.build(args)
        directory = self.out / output.getvalue().strip()
        manifest = json.loads((directory / 'manifest.json').read_text())
        with sqlite3.connect(directory / 'index.sqlite') as db:
            count = db.execute('SELECT COUNT(*) FROM chunks').fetchone()[0]
            timestamp = db.execute("SELECT value FROM meta WHERE key='updated_at'").fetchone()[0]
        self.assertEqual(count, manifest['counts']['chunks'])
        self.assertEqual(timestamp, manifest['built_at'])
    def test_paths_and_digest_verification(self):
        ident = self.build(); directory = self.out / ident; path = directory/'manifest.json'
        m = json.loads(path.read_text()); m['withdrawn'] = [{'item': None, 'path': '../bad', 'ruling': 'withdraw', 'reason': 'x'}]
        os.chmod(path, 0o644); path.write_text(json.dumps(m, sort_keys=True, separators=(',', ':'))+'\n')
        self.assertIn('paths_relative FAILED', self.verify(ident, 1).stdout)
        ruling = Path(self.tmp.name)/'rulings'; ruling.write_text(json.dumps(m['withdrawn'][0])+'\n')
        self.assertIn('path_not_relative', self.run_cli('build','--index',self.db,'--out',self.out,'--corpus',self.root,'--rulings',ruling,code=2).stderr)
    def test_switch_rollback_and_reissue(self):
        one = self.build(); self.run_cli('switch',self.out,one,'--corpus',self.root,'--not-after','2026-01-04T00:00:00Z')
        rows = Path(self.tmp.name)/'rulings'; rows.write_text(json.dumps({'item':None,'path':'docs/a.md','ruling':'withdraw','reason':'test'})+'\n')
        two = self.run_cli('reissue',self.out,'--rulings',rows).stdout.strip()
        self.assertEqual(two, self.run_cli('reissue',self.out,'--rulings',rows).stdout.strip())
        self.verify(two); self.run_cli('switch',self.out,two,'--corpus',self.root,'--not-after','2026-01-04T00:00:00Z')
        self.run_cli('rollback',self.out,'--corpus',self.root)
        pointer = json.loads((self.out/'current.json').read_text()); self.assertEqual((one,two,'2026-01-04T00:00:00Z'), (pointer['release_id'],pointer['previous'],pointer['not_after']))
        status = json.loads(self.run_cli('status',self.out,'--json','--now','2026-01-03T00:00:00Z').stdout)
        self.assertEqual('expires in 1 days', status['expiry'])
        self.run_cli('switch',self.out,one,'--corpus',self.root, '--not-after','bad',code=2)
    def test_refusals_and_mismatched_corpus(self):
        self.run_cli('reissue',self.out,'--rulings','missing',code=2)
        (self.root/'docs/a.md').write_text('changed')
        self.assertIn('dirty_tree', self.run_cli('build','--index',self.db,'--out',self.out,'--corpus',self.root,code=2).stderr)
        self.git('checkout','--','docs/a.md'); ident = self.build()
        (self.root/'docs/a.md').write_text('new'); self.git('add','.'); self.git('commit','-qm','new')
        self.assertIn('corpus_commit differs', self.verify(ident).stdout)

if __name__ == '__main__': unittest.main()
