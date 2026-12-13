"""Seal and manage offline corpus index releases."""
import argparse
import contextlib
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = os.environ.get('CORPUS_RELEASES', '/var/lib/agent-platform/corpus-releases')
TIME = re.compile(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ\Z')
HEX = re.compile(r'[0-9a-f]{16}\Z')

class Refusal(Exception):
    pass

def refuse(code, detail):
    raise Refusal(f'{code}: {detail}')

def encoded(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')) + '\n').encode()

def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def valid_time(value):
    try:
        return isinstance(value, str) and bool(TIME.fullmatch(value)) and bool(dt.datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ'))
    except ValueError:
        return False

def relative(path):
    return isinstance(path, str) and bool(path) and not PurePosixPath(path).is_absolute() and '..' not in PurePosixPath(path).parts

def git(root, *args):
    p = subprocess.run(['git', '-C', str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        refuse('no_repository', 'cannot read corpus HEAD')
    return p.stdout

def sums(root):
    result = {}
    for line in (root / 'SHA256SUMS').read_text().splitlines():
        sha, path = line.split('  ', 1)
        result[path.removeprefix('./')] = sha
    return result

def database(path, immutable=False):
    uri = path.resolve().as_uri() + ('?mode=ro&immutable=1' if immutable else '?mode=ro')
    return sqlite3.connect(uri, uri=True)

def rulings(path):
    if not path:
        return []
    rows = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    for row in rows:
        if not isinstance(row, dict) or set(row) != {'item', 'path', 'ruling', 'reason'}:
            refuse('rulings_form', 'invalid ruling')
        if not relative(row['path']):
            refuse('path_not_relative', str(row['path']))
    return sorted(rows, key=lambda row: row['path'])

def release_id(manifest):
    return hashlib.sha256(encoded({k: v for k, v in manifest.items() if k != 'release_id'})).hexdigest()[:16]

def publish(out, manifest, source, link=False):
    out.mkdir(parents=True, exist_ok=True)
    # Only this tool's abandoned temporary directories are removed.
    for p in out.glob('.release-*'):
        if p.is_dir() and not p.is_symlink():
            shutil.rmtree(p)
    tmp = Path(tempfile.mkdtemp(prefix='.release-', dir=out))
    try:
        dest = tmp / 'index.sqlite'
        if link:
            try:
                os.link(source, dest)
            except OSError:
                shutil.copyfile(source, dest)
        else:
            try:
                with contextlib.closing(database(source)) as src, contextlib.closing(sqlite3.connect(dest)) as dst:
                    src.backup(dst)
                    dst.execute('PRAGMA journal_mode=DELETE')
            except sqlite3.Error as e:
                refuse('index_unreadable', str(e))
        if callable(manifest):
            manifest = manifest(dest)
        manifest['index'] = {'file': 'index.sqlite', 'bytes': dest.stat().st_size, 'sha256': digest(dest)}
        manifest['release_id'] = release_id(manifest)
        data = encoded(manifest)
        target = out / manifest['release_id']
        if target.exists():
            if (target / 'manifest.json').read_bytes() != data:
                refuse('release_exists', str(target))
            print(manifest['release_id'])
            return
        (tmp / 'manifest.json').write_bytes(data)
        if not link or dest.stat().st_ino != source.stat().st_ino or dest.stat().st_dev != source.stat().st_dev:
            os.chmod(dest, 0o444)
        os.chmod(tmp / 'manifest.json', 0o444)
        tmp.rename(target)
        print(manifest['release_id'])
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)

def build(a):
    root = Path(a.corpus).resolve()
    head = git(root, 'rev-parse', 'HEAD').decode().strip()
    if git(root, 'status', '--porcelain', '--untracked-files=no'):
        refuse('dirty_tree', 'tracked files differ from HEAD')
    builder_path = root / 'tools/build_embeddings.py'
    if not builder_path.is_file():
        refuse('index_unreadable', 'missing index builder')
    spec = importlib.util.spec_from_file_location('corpus_builder', builder_path)
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    def describe(snapshot):
        try:
            with contextlib.closing(database(snapshot, immutable=True)) as db:
                meta = dict(db.execute('SELECT key,value FROM meta'))
                files = dict(db.execute('SELECT path,sha256 FROM files'))
                by_root = dict(db.execute('SELECT root,COUNT(*) FROM files GROUP BY root'))
                by_class = dict(db.execute('SELECT source_class,COUNT(*) FROM chunks GROUP BY source_class'))
                recipe = {'model': meta['model'], 'dim': int(meta['dim']), 'dtype': meta['dtype'], 'index_schema': int(meta['schema_version']), 'builder_sha256': digest(builder_path)}
        except (OSError, sqlite3.Error, KeyError, ValueError) as e:
            refuse('index_unreadable', str(e))
        timestamp = a.built_at or meta.get('updated_at')
        if not valid_time(timestamp):
            refuse('built_at_unknown', 'index build time missing or invalid')
        checksums = sums(root)
        tracked = set(git(root, 'ls-files', '-z').decode().split('\0'))
        candidates = {rel for _, rel, _, _ in builder.discover_files(root, builder.VALID_ROOTS)} & tracked
        manifest = {'schema': 1, 'corpus_commit': head, 'sums_sha256': digest(root / 'SHA256SUMS'),
                    'recipe': recipe, 'counts': {'files': len(files), 'chunks': sum(by_class.values()), 'by_root': by_root, 'by_class': by_class},
                    'coverage': {'stale': sorted(p for p, sha in files.items() if checksums.get(p) != sha), 'unindexed': sorted(candidates - files.keys())},
                    'eval': json.loads(Path(a.eval).read_text()) if a.eval else None, 'parent': a.parent,
                    'built_at': timestamp, 'withdrawn': rulings(a.rulings)}
        return manifest
    publish(Path(a.out), describe, Path(a.index))

def form(m):
    try:
        return (isinstance(m, dict) and set(m) == {'schema','release_id','corpus_commit','sums_sha256','index','recipe','counts','coverage','eval','parent','built_at','withdrawn'} and m['schema'] == 1
                and isinstance(m['release_id'], str) and bool(HEX.fullmatch(m['release_id']))
                and isinstance(m['corpus_commit'], str) and bool(re.fullmatch('[0-9a-f]{40}', m['corpus_commit']))
                and isinstance(m['sums_sha256'], str) and bool(re.fullmatch('[0-9a-f]{64}', m['sums_sha256']))
                and set(m['index']) == {'file','bytes','sha256'} and m['index']['file'] == 'index.sqlite'
                and isinstance(m['index']['bytes'], int) and m['index']['bytes'] >= 0 and bool(re.fullmatch('[0-9a-f]{64}', m['index']['sha256']))
                and set(m['recipe']) == {'model','dim','dtype','index_schema','builder_sha256'}
                and set(m['counts']) == {'files','chunks','by_root','by_class'}
                and set(m['coverage']) == {'stale','unindexed'}
                and all(isinstance(m['coverage'][k], list) and all(isinstance(x, str) for x in m['coverage'][k]) and m['coverage'][k] == sorted(set(m['coverage'][k])) for k in ('stale','unindexed'))
                and (m['eval'] is None or isinstance(m['eval'], dict))
                and (m['parent'] is None or isinstance(m['parent'], str) and bool(HEX.fullmatch(m['parent'])))
                and valid_time(m['built_at']) and isinstance(m['withdrawn'], list)
                and all(isinstance(x, dict) and set(x) == {'item','path','ruling','reason'} and isinstance(x['path'], str) for x in m['withdrawn'])
                and m['withdrawn'] == sorted(m['withdrawn'], key=lambda x: x['path']))
    except (TypeError, KeyError, ValueError):
        return False

def verify(directory, root):
    ok = True
    def check(name, result, detail='invalid'):
        nonlocal ok
        print(f'verify: {name} ok' if result else f'verify: {name} FAILED {detail}')
        ok &= bool(result)
    try:
        raw = (directory / 'manifest.json').read_bytes()
        m = json.loads(raw)
        valid = form(m) and raw == encoded(m)
    except (OSError, ValueError, TypeError):
        m, valid = {}, False
    check('manifest_form', valid)
    check('release_id', valid and release_id(m) == m['release_id'] and directory.name == m['release_id'])
    paths_ok = valid and relative(m['index']['file']) and all(relative(x['path']) for x in m['withdrawn'])
    try:
        index_ok = paths_ok and not (directory / m['index']['file']).is_symlink() and (directory / m['index']['file']).stat().st_size == m['index']['bytes'] and digest(directory / m['index']['file']) == m['index']['sha256']
    except OSError:
        index_ok = False
    check('index_sha256', index_ok)
    check('paths_relative', paths_ok)
    try:
        head = git(root, 'rev-parse', 'HEAD').decode().strip()
    except Refusal:
        head = None
    if head is None:
        print('verify: corpus_commit unknown')
    elif not valid or head != m['corpus_commit']:
        print(f'verify: corpus_commit differs {head}')
    else:
        try:
            check('sums_sha256', digest(root / 'SHA256SUMS') == m['sums_sha256'])
            entries = sums(root)
            with contextlib.closing(database(directory / 'index.sqlite', immutable=True)) as db:
                files = dict(db.execute('SELECT path,sha256 FROM files'))
            stale = set(m['coverage']['stale'])
            check('file_digests', stale <= files.keys() and all((entries.get(p) != sha) == (p in stale) for p, sha in files.items()))
        except (OSError, ValueError, sqlite3.Error):
            check('file_digests', False)
    return bool(ok)

def pointer(out):
    try:
        return json.loads((out / 'current.json').read_text())
    except FileNotFoundError:
        return None

def switch(out, ident, root, expiry):
    if not HEX.fullmatch(ident):
        refuse('release_id', 'invalid release id')
    if expiry is not None and not valid_time(expiry):
        refuse('not_after_form', str(expiry))
    if not verify(out / ident, root):
        refuse('verify_failed', ident)
    old = pointer(out)
    if old and old['release_id'] == ident and old['not_after'] == expiry:
        return
    previous = old['previous'] if old and old['release_id'] == ident else old['release_id'] if old else None
    data = {'release_id': ident, 'previous': previous, 'switched_at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'not_after': expiry}
    fd, name = tempfile.mkstemp(prefix='.current-', dir=out)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(encoded(data))
        os.replace(name, out / 'current.json')
    finally:
        if os.path.exists(name):
            os.unlink(name)

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='command', required=True)
    b = sub.add_parser('build'); b.add_argument('--index', required=True); b.add_argument('--out', default=DEFAULT); b.add_argument('--corpus', default=str(ROOT)); b.add_argument('--eval'); b.add_argument('--parent'); b.add_argument('--rulings'); b.add_argument('--built-at')
    v = sub.add_parser('verify'); v.add_argument('release'); v.add_argument('--corpus', default=str(ROOT))
    s = sub.add_parser('switch'); s.add_argument('releases', nargs='?', default=DEFAULT); s.add_argument('id'); s.add_argument('--corpus', default=str(ROOT)); s.add_argument('--not-after')
    r = sub.add_parser('rollback'); r.add_argument('releases', nargs='?', default=DEFAULT); r.add_argument('--corpus', default=str(ROOT))
    q = sub.add_parser('reissue'); q.add_argument('releases', nargs='?', default=DEFAULT); q.add_argument('--rulings', required=True)
    t = sub.add_parser('status'); t.add_argument('releases', nargs='?', default=DEFAULT); t.add_argument('--json', action='store_true'); t.add_argument('--now')
    a = p.parse_args()
    try:
        if a.command == 'build':
            if a.parent is not None and not HEX.fullmatch(a.parent): refuse('release_id', 'invalid parent')
            build(a)
        elif a.command == 'verify':
            return 0 if verify(Path(a.release), Path(a.corpus)) else 1
        elif a.command == 'switch':
            switch(Path(a.releases), a.id, Path(a.corpus), a.not_after)
        elif a.command == 'rollback':
            out = Path(a.releases); old = pointer(out)
            if not old or not old.get('previous'): refuse('no_previous', 'no previous release')
            switch(out, old['previous'], Path(a.corpus), old['not_after'])
        elif a.command == 'reissue':
            out = Path(a.releases); old = pointer(out)
            if not old: refuse('no_current', 'no current release')
            ident = old['release_id']
            if not HEX.fullmatch(ident): refuse('release_id', 'invalid current id')
            m = json.loads((out / ident / 'manifest.json').read_text())
            if not form(m) or release_id(m) != ident or digest(out / ident / 'index.sqlite') != m['index']['sha256']: refuse('verify_failed', ident)
            m['parent'] = ident; m['withdrawn'] = rulings(a.rulings)
            publish(out, m, out / ident / 'index.sqlite', link=True)
        else:
            out = Path(a.releases); old = pointer(out); m = json.loads((out / old['release_id'] / 'manifest.json').read_text()) if old else None
            now = a.now or dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            if not valid_time(now): refuse('now_form', now)
            expiry = old['not_after'] if old else None; expiry_status = None
            if expiry:
                delta = dt.datetime.strptime(expiry, '%Y-%m-%dT%H:%M:%SZ') - dt.datetime.strptime(now, '%Y-%m-%dT%H:%M:%SZ')
                if delta.total_seconds() <= 0: expiry_status = 'expired'
                elif delta.total_seconds() <= 3 * 86400: expiry_status = f'expires in {(delta.total_seconds() + 86399) // 86400:.0f} days'
            result = {'release_id': old['release_id'] if old else None, 'parent': m['parent'] if m else None, 'built_at': m['built_at'] if m else None, 'not_after': expiry, 'expiry': expiry_status, 'withdrawn': len(m['withdrawn']) if m else 0, 'releases': sorted(x.name for x in out.iterdir() if x.is_dir() and HEX.fullmatch(x.name)) if out.exists() else []}
            print(json.dumps(result, sort_keys=True) if a.json else '\n'.join(f'{k}: {v}' for k, v in result.items()))
    except Refusal as e:
        print(f'release: {e}', file=sys.stderr); return 2
    except (OSError, ValueError, KeyError, TypeError, sqlite3.Error) as e:
        print(f'release: error: {e}', file=sys.stderr); return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
