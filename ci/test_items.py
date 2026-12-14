"""The rendered copy items and their refusal boundaries."""
import hashlib
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("items_engine", ROOT / "ci/check_palantir.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


def record(path, source=None, **fields):
    obj = dict(path=path, sha256="0" * 64, **{"class": "documentation"}, source=source,
               copied=None, title=None, former=[])
    obj.update(fields)
    return obj


class Items(unittest.TestCase):
    def setUp(self):
        engine.use(engine.PALANTIR)
        self.state = engine.State(ROOT)

    def rows(self, *objects):
        self.state.records = {o['path']: (i, o) for i, o in enumerate(objects, 1)}
        return [json.loads(line) for line in engine.render_items(self.state, validate=True).splitlines()]

    def codes(self):
        return {error.split('@')[0] for error in self.state.errors}

    def test_duplicate_of_follows_same_as(self):
        a = record('a', 'https://a')
        b = record('b', 'https://b', same_as='a')
        c = record('c', 'https://c', same_as='b', copied='1970-01-02')
        d = record('d', 'https://d', same_as='missing')
        x = record('x', 'https://x', same_as='y')
        y = record('y', 'https://y', same_as='x')
        rows = {r['item']: r for r in self.rows(a, b, c, d, x, y)}
        self.assertEqual(rows['https://c']['duplicate_of'], 'https://a')
        self.assertEqual(rows['https://c']['time'], 86400)
        self.assertIsNone(rows['https://d']['duplicate_of'])
        self.assertIsNone(rows['https://x']['duplicate_of'])

    def test_two_talks_one_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            shutil.copytree(ROOT / 'ci/fixtures/palantir/valid', root, dirs_exist_ok=True)
            manifest = root / 'palantir/index/manifest.jsonl'
            rows = [json.loads(line) for line in manifest.read_text().splitlines()]
            for row in rows:
                if row['class'] == 'talk':
                    row['source'] = 'https://example.test/shared'
            manifest.write_text(''.join(json.dumps(row) + '\n' for row in rows))
            s = engine.check(root, rendering=True)
            self.assertIn('source_duplicate', {e.split('@')[0] for e in s.errors})

    def test_roots_share_no_item(self):
        keys = []
        for area in ('palantir', 'anthropic'):
            p = ROOT / area / 'index/items.jsonl'
            keys.extend(json.loads(line)['item'] for line in p.read_text().splitlines())
        self.assertTrue(keys)
        self.assertEqual(len(keys), len(set(keys)))

    def test_keys_and_limits(self):
        a = record('a', former=['old'])
        b = record('b', source='x' * 513, copied='1969-12-31')
        c = record('c', source='x' * 513, title='z' * 65537)
        d = record('d', source='bad\ud800')
        rows = self.rows(a, b, c, d)
        self.assertEqual(rows[0]['item'], 'path:old')
        self.assertTrue({'item_duplicate', 'item_too_long', 'item_text_invalid',
                         'item_row_too_long'} <= self.codes())

    def test_missing_and_modified_items_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            shutil.copytree(ROOT / 'ci/fixtures/palantir/valid', root, dirs_exist_ok=True)
            items = root / 'palantir/index/items.jsonl'
            items.unlink()
            s = engine.check(root)
            engine.check_rendered(s)
            self.assertIn('render_differs@palantir/index/items.jsonl', s.errors)

    def test_symlink_write_path_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            shutil.copytree(ROOT / 'ci/fixtures/palantir/valid', root, dirs_exist_ok=True)
            items = root / 'palantir/index/items.jsonl'
            items.unlink()
            items.symlink_to(root / 'target')
            s = engine.State(root)
            engine.check_write_paths(s, ['palantir/index/items.jsonl'])
            self.assertIn('items_not_regular', {e.split('@')[0] for e in s.errors})

    def test_lone_surrogate_title_is_refused_not_a_crash(self):
        for area, target, prog in (
                ('palantir', 'palantir/docs/widgetry/ledger/overview.md', 'check_palantir.py'),
                ('anthropic', 'anthropic/writing/news/widget-launch.md', 'check_anthropic.py')):
            for args in ((), ('--render',)):
                with tempfile.TemporaryDirectory() as tmp:
                    root = pathlib.Path(tmp)
                    shutil.copytree(ROOT / 'ci/fixtures' / area / 'valid', root, dirs_exist_ok=True)
                    (root / 'ci').mkdir()
                    for f in ('check_palantir.py', 'check_anthropic.py'):
                        shutil.copy2(ROOT / 'ci' / f, root / 'ci' / f)
                    m = root / area / 'index/manifest.jsonl'
                    rows = [json.loads(line) for line in m.read_text().splitlines()]
                    for r in rows:
                        if r['path'] == target:
                            r['title'] = 'Bad BAD_SURR title'
                    m.write_text(''.join(json.dumps(r).replace('BAD_SURR', '\\ud800') + '\n' for r in rows))
                    p = subprocess.run([sys.executable, '-I', '-B', 'ci/' + prog, *args], cwd=root,
                                       capture_output=True, text=True)
                    self.assertNotIn('Traceback', p.stderr)
                    self.assertIn('item_text_invalid', p.stdout)

    def test_raw_chain_renders_no_duplicate_of(self):
        # R58: duplicate_of is the item at the end of the same_as chain; a record of class raw
        # renders no item, so a chain ending there gives null, directly or through a copy.
        r = record('r', 'https://r', **{'class': 'raw'})
        b = record('b', 'https://b', same_as='r')
        c = record('c', 'https://c', same_as='b')
        a = record('a', 'https://a')
        d = record('d', 'https://d', same_as='a')
        rows = {row['item']: row for row in self.rows(r, b, c, a, d)}
        self.assertNotIn('https://r', rows)
        self.assertIsNone(rows['https://b']['duplicate_of'])
        self.assertIsNone(rows['https://c']['duplicate_of'])
        self.assertEqual(rows['https://d']['duplicate_of'], 'https://a')
        self.assertFalse(self.state.errors)

    def test_items_file_too_large_is_refused_and_not_written(self):
        # R58: an items.jsonl over 16 MiB is refused items_file_too_large before writing,
        # though no one of its lines is over the 64 KiB line bound.
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            shutil.copytree(ROOT / 'ci/fixtures/palantir/valid', root, dirs_exist_ok=True)
            (root / 'ci').mkdir()
            for f in ('check_palantir.py', 'check_anthropic.py'):
                shutil.copy2(ROOT / 'ci' / f, root / 'ci' / f)
            m = root / 'palantir/index/manifest.jsonl'
            rows = [json.loads(line) for line in m.read_text().splitlines()]
            title = 't' * 60000
            for i in range(300):
                rel = f'palantir/docs/widgetry/ledger/bulk-{i:03d}.md'
                body = f'# Bulk {i}\n\nBulk page {i} of the invented ledger.\n'.encode()
                (root / rel).write_bytes(body)
                rows.append(dict(path=rel, sha256=hashlib.sha256(body).hexdigest(),
                                 **{'class': 'documentation'},
                                 source=f'https://docs.example.org/widgetry/ledger/bulk-{i:03d}/',
                                 copied='2026-01-15', title=title, former=[]))
            rows.sort(key=lambda row: row['path'].encode('utf-8'))
            m.write_text(''.join(json.dumps(row) + '\n' for row in rows))
            items = root / 'palantir/index/items.jsonl'
            before = items.read_bytes()
            p = subprocess.run([sys.executable, '-I', '-B', 'ci/check_palantir.py', '--render'],
                               cwd=root, capture_output=True, text=True)
            self.assertNotIn('Traceback', p.stderr)
            self.assertNotEqual(p.returncode, 0)
            self.assertIn('items_file_too_large@palantir/index/items.jsonl', p.stdout.splitlines())
            self.assertNotIn('item_row_too_long', p.stdout)
            self.assertEqual(items.read_bytes(), before)
            s = engine.check(root, rendering=True)
            text = engine.render_items(s, validate=True)
            self.assertGreater(len(text.encode('utf-8')), 16 * 1024 * 1024)
            self.assertTrue(all(len(line.encode('utf-8')) <= 65536 for line in text.splitlines()))
            self.assertIn('items_file_too_large', {e.split('@')[0] for e in s.errors})


if __name__ == '__main__':
    unittest.main()
