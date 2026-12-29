"""Release-aware reads and index copying, using only scratch data."""
import contextlib
import hashlib
import importlib.util
import io
import json
import pathlib
import shutil
import sqlite3
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'tools' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReleaseRead(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        shutil.copytree(ROOT / 'ci/fixtures/palantir/valid', self.root, dirs_exist_ok=True)
        self.find = load('find')
        self.builder = load('build_embeddings')
        self.release = load('release')
        self.releases = self.root / 'releases'
        self.ident = '1234567890abcdef'
        self.directory = self.releases / self.ident
        self.directory.mkdir(parents=True)
        self.doc = 'palantir/docs/widgetry/overview.md'
        # Pick an actual file, without relying on fixture names.
        self.doc = next(p.relative_to(self.root).as_posix() for p in (self.root / 'palantir/docs').rglob('*.md') if 'crate' in p.read_text().lower())
        self.make_manifest()
        self.pointer()

    def make_manifest(self, withdrawn=(), context=None):
        m = {'schema': 1, 'release_id': self.ident, 'corpus_commit': 'a'*40,
             'sums_sha256': 'b'*64, 'index': {'file':'index.sqlite','bytes':0,'sha256':'c'*64},
             'recipe': {'model':'x','dim':1,'dtype':'float32','index_schema':1,'builder_sha256':'d'*64},
             'counts': {'files':0,'chunks':0,'by_root':{},'by_class':{}},
             'coverage': {'stale':[], 'unindexed':[]}, 'eval':None, 'parent':None,
             'built_at':'2026-01-01T00:00:00Z',
             'withdrawn':[{'item':'x','path':p,'ruling':'withdraw','reason':'x'} for p in sorted(withdrawn)]}
        if context is not None:
            m['recipe']['context'] = context
        (self.directory / 'manifest.json').write_text(json.dumps(m))

    def pointer(self, expiry=None):
        (self.releases / 'current.json').write_text(json.dumps({'release_id':self.ident, 'previous':None,
            'switched_at':'2026-01-01T00:00:00Z', 'not_after':expiry}))

    def run_find(self, args):
        out = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.find.main(args, root=self.root, releases=self.releases, embed_fn=lambda q: [1.0])
        out.flush()
        return code, out.buffer.getvalue().decode(), err.getvalue()

    def test_release_withdrawal_and_missing_pointer(self):
        code, out, _ = self.run_find(['crate'])
        self.assertEqual(code, 0)
        self.assertIn('release: '+self.ident, out)
        state = self.find.release_state()
        terms, *_ = self.find.parse(['crate'])
        _, before = self.find.find(self.root, terms, self.find.FULL_HITS + self.find.ROW_HITS, state, show_rows=False)
        (self.releases / 'current.json').unlink()
        self.assertEqual(self.run_find(['crate'])[:2], (0, before))
        self.make_manifest([self.doc]); self.pointer()
        _, out, _ = self.run_find(['crate'])
        self.assertFalse(any(line.startswith(self.doc + ':') for line in out.splitlines()))
        self.assertRegex(out, r'[1-9][0-9]* withdrawn hits dropped')

    def test_release_recipe_context_served_and_withdrawal(self):
        context = {'model': 'gemini-x', 'prompt_version': 'p1-7a091b0d', 'rows': 9, 'context_rows': 4}
        self.make_manifest(context=context)
        code, out, _ = self.run_find(['crate'])
        self.assertEqual(code, 0)
        self.assertIn('release: ' + self.ident, out)
        self.assertNotIn('unreadable', out)
        self.assertIn('\nsearch: scan\n', out)  # context, but no index holding chunk_fts: the scan (R41)
        self.assertTrue(any(line.startswith(self.doc + ':') for line in out.splitlines()))
        self.make_manifest([self.doc], context=context)
        code, out, _ = self.run_find(['crate'])
        self.assertIn('release: ' + self.ident, out)
        self.assertFalse(any(line.startswith(self.doc + ':') for line in out.splitlines()))
        self.assertRegex(out, r'[1-9][0-9]* withdrawn hits dropped')
        self.make_manifest(context=dict(context, context_rows=10))
        self.assertIn('none (current.json unreadable)', self.run_find(['crate'])[1])

    def test_expiry_and_unreadable(self):
        self.pointer('2000-01-01T00:00:00Z')
        code, out, err = self.run_find(['crate'])
        self.assertEqual((code, err), (0, ''))
        first = out.splitlines()[0]
        self.assertIn('ranking by scan', first)
        self.assertIn('expired 2000-01-01T00:00:00Z', first)
        self.assertIn('\nsearch: scan\n', out)
        code, out, _ = self.run_find(['--expired-ok', 'crate'])
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith('find: release '))
        self.pointer('invalid')
        self.assertIn('none (current.json unreadable)', self.run_find(['crate'])[1])
        self.pointer(None)
        self.assertEqual(self.run_find(['crate'])[0], 0)

    def test_semantic_stale_and_release_index(self):
        db = self.builder.init_db(self.directory / 'index.sqlite', dim=1, dtype='float32')
        blob = self.builder.pack_vector([1.0], dim=1, dtype='float32')
        db.execute('INSERT INTO chunks(path,root,start_line,end_line,heading,source_class,doc_date,sha256,preview,embedding) VALUES (?,?,?,?,?,?,?,?,?,?)',
                   (self.doc, 'palantir', 1, 3, 'x', 'documentation', 'x', '0'*64, 'x', blob))
        db.commit(); db.close()
        code, out, err = self.run_find(['--hybrid', '--root', 'palantir', 'unmatchablequery'])
        self.assertEqual(code, 1, err)
        self.assertIn('1 stale rows dropped', out)
        self.assertFalse(any(line.startswith(self.doc + ':') for line in out.splitlines()))
        db = sqlite3.connect(self.directory / 'index.sqlite')
        db.execute('UPDATE chunks SET sha256=?', (hashlib.sha256((self.root / self.doc).read_bytes()).hexdigest(),))
        db.commit(); db.close()
        self.make_manifest([self.doc])
        code, out, _ = self.run_find(['--hybrid', '--root', 'palantir', 'unmatchablequery'])
        self.assertEqual(code, 1)
        self.assertIn('1 withdrawn hits dropped', out)
        self.assertEqual(set(p.name for p in self.directory.iterdir()), {'manifest.json', 'index.sqlite'})

    def test_explicit_index_and_stale_without_release(self):
        dbpath = self.root / 'outside.sqlite'
        db = self.builder.init_db(dbpath, dim=1, dtype='float32')
        blob = self.builder.pack_vector([1.0], dim=1, dtype='float32')
        db.execute('INSERT INTO chunks(path,root,start_line,end_line,heading,source_class,doc_date,sha256,preview,embedding) VALUES (?,?,?,?,?,?,?,?,?,?)',
                   (self.doc, 'palantir', 1, 3, 'x', 'documentation', 'x', '0'*64, 'x', blob))
        db.commit(); db.close()
        args = ['--hybrid', '--root', 'palantir', '--vector-db', str(dbpath), 'unmatchablequery']
        code, out, _ = self.run_find(args)
        self.assertEqual(code, 1)
        self.assertIn('1 stale rows dropped', out)
        self.assertIn(' · index ' + str(dbpath), out)
        (self.releases / 'current.json').unlink()
        code, out, _ = self.run_find(args)
        self.assertEqual(code, 1)
        self.assertIn('release: none · built - · 1 stale rows dropped', out)

    def test_backup_recipe_and_read_only(self):
        source = self.root / 'source.sqlite'
        db = self.builder.init_db(source, dim=1, dtype='float32'); db.close()
        dest = self.root / 'copy.sqlite'
        base = ['--from', str(source), '--db', str(dest), '--dim', '1', '--dtype', 'float32', '--corpus-root', str(self.root / 'empty')]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.builder.main(base + ['--dry-run']), 0)
            self.assertFalse(dest.exists())
            self.assertEqual(self.builder.main(base), 0)
            self.assertTrue(dest.exists())
            self.assertEqual(self.builder.main(base), 2)
            self.assertEqual(self.builder.main(base[:3] + [str(self.root / 'other.sqlite')] + base[4:] + ['--dim', '2']), 2)
            self.assertEqual(self.builder.main(['--db', str(self.directory / 'index.sqlite'), '--repack-float16']), 2)
        db = sqlite3.connect(dest)
        self.assertIn('updated_at', dict(db.execute('SELECT key,value FROM meta')))
        db.close()


if __name__ == '__main__':
    unittest.main()
