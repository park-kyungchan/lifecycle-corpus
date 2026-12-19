"""Seal and manage offline corpus index releases."""
import argparse
import contextlib
import datetime as dt
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RELEASES = '/var/lib/agent-platform/corpus-releases'
DEFAULT_STORE = '/var/lib/ontology-platform/ont/corpus'
DEFAULT = os.environ.get('CORPUS_RELEASES', DEFAULT_RELEASES)
CLIENT = 'corpus-release'
TIME = re.compile(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ\Z')
HEX = re.compile(r'[0-9a-f]{16}\Z')
RECIPE = {'model','dim','dtype','index_schema','builder_sha256'}
CONTEXT = {'model','prompt_version','rows','context_rows'}
SCORE_FIELDS = ('sealed_documentation', 'sealed_writing', 'sealed_transcript', 'authority_defects', 'eval_digest')
REISSUE_DIFF_KEYS = {'release_id', 'parent', 'withdrawn'}
BUILD_LOCK = '.build.lock'
POINTER_LOCK = '.current.lock'

class Refusal(Exception):
    pass

def refuse(code, detail):
    raise Refusal(f'{code}: {detail}')

def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'))

def encoded(obj):
    return (canonical_json(obj) + '\n').encode('utf-8')

def default_releases():
    return os.environ.get('CORPUS_RELEASES') or DEFAULT_RELEASES

def store_dir():
    return os.environ.get('CORPUS_STORE') or DEFAULT_STORE

def ont_bin():
    return os.environ.get('ONT') or 'ont'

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

def working_digest(path):
    try:
        return digest(path)
    except OSError:
        return None

@contextlib.contextmanager
def locked(out, name):
    # An exclusive lock on a file of the releases directory; a second holder waits.
    fd = os.open(out / name, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)

def sync(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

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

def publish(out, manifest, source, link=False, quiet=False, root=None):
    try:
        out.mkdir(parents=True)
        os.chmod(out, 0o755)
    except FileExistsError:
        pass
    # Every build holds the build lock while its temporary directory exists, so
    # a .release-* seen under the lock is abandoned by a killed build.
    with locked(out, BUILD_LOCK):
        for p in out.glob('.release-*'):
            if p.is_dir() and not p.is_symlink():
                shutil.rmtree(p)
        return seal(out, manifest, source, link, quiet, root)

def seal(out, manifest, source, link, quiet, root):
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
        if target.exists() or target.is_symlink():
            lines = []
            if not verify(target, root or ROOT, emit=lines.append):
                failed = [line.split()[1] for line in lines if ' FAILED' in line]
                refuse('release_damaged', f"{manifest['release_id']} fails verify ({', '.join(failed)})")
            if (target / 'manifest.json').read_bytes() != data:
                refuse('release_exists', str(target))
            if not quiet:
                print(manifest['release_id'])
            return manifest['release_id']
        with open(tmp / 'manifest.json', 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if not link or dest.stat().st_ino != source.stat().st_ino or dest.stat().st_dev != source.stat().st_dev:
            sync(dest)
            os.chmod(dest, 0o444)
        os.chmod(tmp / 'manifest.json', 0o444)
        os.chmod(tmp, 0o755)
        sync(tmp)
        tmp.rename(target)
        sync(out)
        if not quiet:
            print(manifest['release_id'])
        return manifest['release_id']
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
                # The full-text table of tools/build_fts.py (R40), named by its meta rows; a
                # snapshot without it keeps the recipe's five keys.
                if db.execute("SELECT 1 FROM sqlite_master WHERE name='chunk_fts'").fetchone():
                    recipe['context'] = {'model': meta['fts_model'], 'prompt_version': meta['fts_prompt_version'],
                                         'rows': int(meta['fts_rows']), 'context_rows': int(meta['fts_context_rows'])}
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
    publish(Path(a.out), describe, Path(a.index), root=root)

def count(value):
    return type(value) is int and value >= 0

def recipe_form(r):
    if set(r) == RECIPE:
        return True
    c = r.get('context')
    return (set(r) == RECIPE | {'context'} and isinstance(c, dict) and set(c) == CONTEXT
            and isinstance(c['model'], str) and bool(c['model']) and isinstance(c['prompt_version'], str) and bool(c['prompt_version'])
            and count(c['rows']) and count(c['context_rows']) and c['context_rows'] <= c['rows'])

def form(m):
    try:
        return (isinstance(m, dict) and set(m) == {'schema','release_id','corpus_commit','sums_sha256','index','recipe','counts','coverage','eval','parent','built_at','withdrawn'} and m['schema'] == 1
                and isinstance(m['release_id'], str) and bool(HEX.fullmatch(m['release_id']))
                and isinstance(m['corpus_commit'], str) and bool(re.fullmatch('[0-9a-f]{40}', m['corpus_commit']))
                and isinstance(m['sums_sha256'], str) and bool(re.fullmatch('[0-9a-f]{64}', m['sums_sha256']))
                and set(m['index']) == {'file','bytes','sha256'} and m['index']['file'] == 'index.sqlite'
                and isinstance(m['index']['bytes'], int) and m['index']['bytes'] >= 0 and bool(re.fullmatch('[0-9a-f]{64}', m['index']['sha256']))
                and isinstance(m['recipe'], dict) and recipe_form(m['recipe'])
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

def verify(directory, root, emit=print):
    ok = True
    def check(name, result, detail='invalid'):
        nonlocal ok
        emit(f'verify: {name} ok' if result else f'verify: {name} FAILED {detail}')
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
        emit('verify: corpus_commit unknown')
    elif not valid or head != m['corpus_commit']:
        emit(f'verify: corpus_commit differs {head}')
    else:
        try:
            check('sums_sha256', digest(root / 'SHA256SUMS') == m['sums_sha256'])
            entries = sums(root)
            with contextlib.closing(database(directory / 'index.sqlite', immutable=True)) as db:
                files = dict(db.execute('SELECT path,sha256 FROM files'))
            stale = set(m['coverage']['stale'])
            # The index's digests against the checksum list (stale exactly where they differ),
            # and each indexed file's working bytes against its line of the checksum list,
            # which the manifest pins by sums_sha256.
            listed = stale <= files.keys() and all((entries.get(p) != sha) == (p in stale) for p, sha in files.items())
            check('file_digests', listed and all(relative(p) and working_digest(root / p) == entries[p] for p in files if p in entries))
        except (OSError, ValueError, sqlite3.Error):
            check('file_digests', False)
    return bool(ok)

def pointer(out):
    try:
        return json.loads((out / 'current.json').read_text())
    except FileNotFoundError:
        return None

def _write_pointer_unlocked(out, ident, expiry, force=False):
    """Write the exact 4-field current.json while the caller already holds POINTER_LOCK."""
    for p in out.glob('.current-*'):
        if p.is_symlink() or p.is_file():
            p.unlink()
    old = pointer(out)
    if not force and old and old['release_id'] == ident and old['not_after'] == expiry:
        return
    previous = old['previous'] if old and old['release_id'] == ident else old['release_id'] if old else None
    data = {'release_id': ident, 'previous': previous, 'switched_at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'not_after': expiry}
    fd, name = tempfile.mkstemp(prefix='.current-', dir=out)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(encoded(data))
            f.flush()
            os.fchmod(f.fileno(), 0o644)
            os.fsync(f.fileno())
        os.replace(name, out / 'current.json')
        sync(out)
    finally:
        if os.path.exists(name):
            os.unlink(name)

def write_pointer(out, ident, expiry):
    # Every pointer writer holds the pointer lock while its temporary file exists,
    # so a .current-* seen under the lock is left by a killed writer.
    with locked(out, POINTER_LOCK):
        _write_pointer_unlocked(out, ident, expiry)

def switch(out, ident, root, expiry):
    if not HEX.fullmatch(ident):
        refuse('release_id', 'invalid release id')
    if expiry is not None and not valid_time(expiry):
        refuse('not_after_form', str(expiry))
    if not verify(out / ident, root):
        refuse('verify_failed', ident)
    write_pointer(out, ident, expiry)

def ont_env():
    env = dict(os.environ)
    env.pop('ONT_ROLE', None)
    env.pop('ONT_AGENT', None)
    return env

def refusal_from_ont(resp):
    code = resp.get('code') or 'store_refused'
    if code == 'submission_criteria':
        for key in ('failed', 'failed_criteria', 'criteria', 'violations'):
            items = resp.get(key)
            if isinstance(items, list) and items:
                for item in items:
                    if isinstance(item, dict):
                        if item.get('passed') is True or item.get('ok') is True:
                            continue
                        c = item.get('code') or item.get('name')
                        if isinstance(c, str) and c:
                            detail = (item.get('detail') or item.get('message') or item.get('rule')
                                      or item.get('reason') or resp.get('rule') or resp.get('hint') or c)
                            return c, str(detail)
                    elif isinstance(item, str) and item:
                        return item, str(resp.get('rule') or resp.get('hint') or item)
    detail = (resp.get('rule') or resp.get('detail') or resp.get('message')
              or resp.get('field') or resp.get('hint') or code)
    return str(code), str(detail)

def ont_call(args, payload, store=None):
    cmd = [ont_bin(), '--sql-store', str(store or store_dir()), *args]
    try:
        p = subprocess.run(cmd, input=json.dumps(payload, sort_keys=True, ensure_ascii=False),
                           capture_output=True, text=True, env=ont_env())
    except OSError as e:
        refuse('store_unavailable', str(e))
    resp = None
    if p.stdout and p.stdout.strip():
        try:
            resp = json.loads(p.stdout)
        except ValueError:
            resp = None
    if isinstance(resp, dict) and resp.get('status') == 'refused':
        code, detail = refusal_from_ont(resp)
        refuse(code, detail)
    if p.returncode != 0:
        detail = (p.stderr or p.stdout).strip() or f'exit {p.returncode}'
        refuse('store_error', detail)
    if not isinstance(resp, dict):
        refuse('store_error', 'unexpected store response')
    if args and args[0] == 'fn':
        if 'answer' not in resp or 'function' not in resp:
            refuse('store_error', 'unexpected store response')
        return resp
    if resp.get('status') != 'ok':
        refuse('store_error', 'unexpected store response')
    return resp

def obj_id(object_type, native_key, ns):
    return {'object_type': object_type, 'namespace': ns, 'native_key': native_key}

def field_value(obj, name):
    head = obj.get('head')
    if isinstance(head, dict):
        fields = head.get('fields')
        if isinstance(fields, dict) and name in fields:
            val = fields[name]
            if isinstance(val, dict) and 'value' in val:
                return val['value']
            return val
    props = obj.get('properties')
    if isinstance(props, dict) and name in props:
        return props[name]
    return None

def search_all(object_type, limit=None, store=None):
    objs = []
    cont = None
    while True:
        req = {'object_type': object_type, 'limit': limit or 1000}
        if cont is not None:
            req['continuation'] = cont
        resp = ont_call(['search'], req, store=store)
        res = resp.get('result') if isinstance(resp.get('result'), dict) else resp
        batch = res.get('objects')
        if isinstance(batch, list):
            objs.extend(batch)
        cont = res.get('continuation')
        if limit is not None or not cont:
            break
    return objs

def store_namespace(store=None):
    objs = search_all('publication', limit=1, store=store)
    if not objs:
        refuse('store_not_indexed', 'no publication in store')
    ns = objs[0].get('id', {}).get('namespace')
    if not isinstance(ns, dict):
        refuse('store_error', 'publication id missing namespace')
    return ns

def store_releases(store=None):
    by_key = {}
    for obj in search_all('search_release', store=store):
        oid = obj.get('id')
        key = oid.get('native_key') if isinstance(oid, dict) else None
        if not isinstance(key, str):
            continue
        status = field_value(obj, 'status')
        rep = field_value(obj, 'replaces')
        rep_key = rep.get('native_key') if isinstance(rep, dict) else rep if isinstance(rep, str) else None
        scores = {}
        for field in SCORE_FIELDS:
            val = field_value(obj, field)
            if val is not None:
                scores[field] = val
        by_key[key] = {'status': status, 'replaces': rep_key, 'scores': scores}
    published = {k for k, v in by_key.items() if v['status'] == 'published'}
    replaced = {by_key[k]['replaces'] for k in published if by_key[k]['replaces']}
    served_set = published - replaced
    if len(served_set) > 1:
        refuse('multiple_served', ', '.join(sorted(served_set)))
    served = next(iter(served_set)) if served_set else None
    return by_key, served

def fn_rows(resp):
    r = resp.get('result')
    if isinstance(r, list):
        return r
    if isinstance(r, dict):
        for key in ('answer', 'value', 'rows', 'items', 'result'):
            v = r.get(key)
            if isinstance(v, list):
                return v
            if isinstance(v, dict):
                for sub in ('rows', 'items', 'value'):
                    if isinstance(v.get(sub), list):
                        return v[sub]
    for key in ('answer', 'value', 'rows'):
        if isinstance(resp.get(key), list):
            return resp[key]
    return []

def fn_withdrawn_items(store=None):
    resp = ont_call(['fn', 'withdrawn_items'], {}, store=store)
    rows = fn_rows(resp)
    out = []
    for row in rows:
        if isinstance(row, dict) and isinstance(row.get('item'), str) and isinstance(row.get('ruling'), str):
            out.append(row)
    return out

def action_role(action_type):
    return 'corpus_intake' if action_type in ('propose_release', 'record_citation') else 'corpus_steward'

def request_id_for(action_type, parameters):
    if action_type in ('withdraw_publication', 'record_release_eval'):
        return f'{action_type}-{secrets.token_hex(8)}'
    h = hashlib.sha256(canonical_json(parameters).encode('utf-8')).hexdigest()[:16]
    return f'{action_type}-{h}'

def action_validate(action_type, parameters, req_id, store=None):
    body = {
        'action_type': action_type,
        'parameters': parameters,
        'request_id': req_id,
        'role': action_role(action_type),
    }
    resp = ont_call(['action', 'validate', '--client', CLIENT], body, store=store)
    res = resp.get('result') if isinstance(resp.get('result'), dict) else resp
    if res.get('valid') is False or res.get('ok') is False or res.get('failed'):
        code, detail = refusal_from_ont({'code': 'submission_criteria', **res})
        refuse(code, detail)
    return resp

def action_apply(action_type, parameters, req_id, store=None):
    body = {
        'action_type': action_type,
        'parameters': parameters,
        'request_id': req_id,
        'role': action_role(action_type),
    }
    return ont_call(['action', 'apply', '--client', CLIENT], body, store=store)

def corpus_items_at(root, commit):
    names = git(root, 'ls-tree', '-r', '--name-only', commit).decode('utf-8', errors='replace').splitlines()
    item_files = sorted(p for p in names if len(PurePosixPath(p).parts) == 3 and PurePosixPath(p).parts[1:] == ('index', 'items.jsonl'))
    rows = []
    by_item = {}
    for rel in item_files:
        raw = git(root, 'cat-file', 'blob', f'{commit}:{rel}').decode('utf-8')
        for line in raw.splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if isinstance(row, dict) and isinstance(row.get('item'), str) and isinstance(row.get('path'), str):
                rows.append(row)
                by_item[row['item']] = row['path']
    return rows, by_item

def store_rulings_list(open_rulings, root, commit):
    _, by_item = corpus_items_at(root, commit)
    result = []
    for row in open_rulings:
        item = row['item']
        if item not in by_item:
            refuse('ruled_item_unknown', item)
        path = by_item[item]
        if not relative(path):
            refuse('path_not_relative', str(path))
        result.append({
            'item': item,
            'path': path,
            'ruling': row['ruling'],
            'reason': row.get('reason') if isinstance(row.get('reason'), str) else '',
        })
    return sorted(result, key=lambda r: (r['path'], r['item'], r['ruling']))

def unserved_rulings(m, root):
    # The items of the store's open withdrawal rulings that are present at the
    # release's corpus commit and that the release's manifest does not withdraw.
    # The corpus is read only when an open ruling is not carried (R37).
    carried = {w['item'] for w in m['withdrawn']}
    missing = {r['item'] for r in fn_withdrawn_items() if r['item'] not in carried}
    if not missing:
        return []
    _, by_item = corpus_items_at(root, m['corpus_commit'])
    return sorted(missing & by_item.keys())

def read_manifest(out, ident):
    if not HEX.fullmatch(ident):
        refuse('release_id', 'invalid release id')
    path = out / ident / 'manifest.json'
    try:
        raw = path.read_bytes()
        m = json.loads(raw)
    except (OSError, ValueError):
        refuse('verify_failed', ident)
    if not form(m) or raw != encoded(m) or release_id(m) != ident:
        refuse('verify_failed', ident)
    return m, hashlib.sha256(raw).hexdigest()

def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)

def validate_sealed_eval(ev, ident):
    if not isinstance(ev, dict):
        refuse('eval_failed', 'eval must be a JSON object')
    if not is_int(ev.get('misses')):
        refuse('eval_failed', 'eval misses must be an integer')
    if not isinstance(ev.get('by_class'), dict):
        refuse('eval_failed', 'eval missing by_class')
    auth = ev.get('authority')
    if not isinstance(auth, dict) or not is_int(auth.get('transcript_first')):
        refuse('eval_failed', 'eval missing authority.transcript_first')
    gold_sha = ev.get('gold_sha256')
    if not isinstance(gold_sha, str) or not gold_sha:
        refuse('eval_failed', 'eval missing gold_sha256')
    rel = ev.get('release')
    if rel is not None and rel != ident:
        refuse('eval_mismatch', f'eval release {rel} != {ident}')
    return ev

def read_eval_file(path, ident):
    try:
        ev = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, UnicodeDecodeError, ValueError) as e:
        refuse('eval_failed', f'{path}: {e}')
    return validate_sealed_eval(ev, ident)

def run_gold_eval(out, ident, gold_path):
    eval_tool = Path(__file__).resolve().parent / 'eval_retrieval.py'
    if not eval_tool.is_file():
        refuse('eval_failed', f'missing {eval_tool}')
    with tempfile.TemporaryDirectory(prefix='corpus-eval-') as tmp:
        tmp_path = Path(tmp)
        os.symlink((out / ident).resolve(), tmp_path / ident)
        cur = {
            'release_id': ident,
            'previous': None,
            'switched_at': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'not_after': None,
        }
        (tmp_path / 'current.json').write_bytes(encoded(cur))
        cmd = [
            sys.executable, '-I', '-B', str(eval_tool),
            '--sealed', '--gold', str(Path(gold_path).resolve()),
            '--mode', 'lexical', '--max', '10',
            '--releases', str(tmp_path),
        ]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True)
        except OSError as e:
            refuse('eval_failed', str(e))
    if p.returncode != 0:
        detail = (p.stderr or p.stdout).strip() or f'exit {p.returncode}'
        refuse('eval_failed', detail)
    try:
        ev = json.loads(p.stdout)
    except ValueError as e:
        refuse('eval_failed', f'invalid eval JSON: {e}')
    return validate_sealed_eval(ev, ident)

def obtain_eval(out, ident, eval_path, gold_path):
    if eval_path is not None:
        return read_eval_file(eval_path, ident)
    return run_gold_eval(out, ident, gold_path)

def eval_scores(ev):
    scores = {}
    if isinstance(ev, dict) and is_int(ev.get('misses')):
        by_class = ev.get('by_class')
        if isinstance(by_class, dict):
            for cls_name, param_name in (
                ('documentation', 'sealed_documentation'),
                ('blog', 'sealed_writing'),
                ('transcript', 'sealed_transcript'),
            ):
                cls_obj = by_class.get(cls_name)
                if isinstance(cls_obj, dict):
                    hit_at = cls_obj.get('hit_at')
                    if isinstance(hit_at, dict):
                        v = hit_at.get('10')
                        if isinstance(v, (int, float)) and not isinstance(v, bool):
                            scores[param_name] = int(round(1000 * v))
        auth = ev.get('authority')
        if isinstance(auth, dict):
            tf = auth.get('transcript_first')
            if is_int(tf):
                scores['authority_defects'] = tf
        gold = ev.get('gold_sha256')
        if isinstance(gold, str) and gold:
            scores['eval_digest'] = gold
    return scores

def reissue_parent_scores(out, m, releases):
    parent = m.get('parent')
    if not isinstance(parent, str) or parent not in releases:
        return {}
    parent_scores = releases[parent].get('scores') or {}
    if not parent_scores:
        return {}
    try:
        parent_m, _ = read_manifest(out, parent)
    except Refusal:
        return {}
    if m.get('withdrawn') == parent_m.get('withdrawn'):
        return {}
    if all(m.get(k) == parent_m.get(k) for k in m if k not in REISSUE_DIFF_KEYS):
        return dict(parent_scores)
    return {}

def propose_params(ident, m, manifest_digest, ns, ev=None, scores=None):
    params = {
        'search_release': obj_id('search_release', ident, ns),
        'manifest_digest': manifest_digest,
        'corpus_commit': m['corpus_commit'],
        'recipe': canonical_json(m['recipe']),
    }
    if m.get('parent') is not None:
        params['parent'] = obj_id('search_release', m['parent'], ns)
    if scores is not None:
        params.update(scores)
    else:
        params.update(eval_scores(m.get('eval') if ev is None else ev))
    return params

def publish_walk(out, ident, root, eval_path=None, gold_path=None):
    if eval_path is not None and gold_path is not None:
        refuse('usage', '--eval and --gold are mutually exclusive')
    m, manifest_digest = read_manifest(out, ident)
    old = pointer(out)
    if old and old.get('not_after') is not None:
        refuse('replica_pointer', 'pointer has not_after')
    ns = store_namespace()
    releases, served = store_releases()
    if old and old['release_id'] not in (served, ident):
        refuse('pointer_differs', f"pointer is {old['release_id']}, store serves {served}")
    unserved = unserved_rulings(m, root)
    if unserved:
        refuse('rulings_unserved', ', '.join(unserved))
    if served == ident:
        if not old:
            if not verify(out / ident, root):
                refuse('verify_failed', ident)
            write_pointer(out, ident, None)
        return
    if ident not in releases:
        if eval_path is not None or gold_path is not None:
            ev = obtain_eval(out, ident, eval_path, gold_path)
            params = propose_params(ident, m, manifest_digest, ns, ev=ev)
        elif m.get('eval') is not None:
            params = propose_params(ident, m, manifest_digest, ns)
        else:
            inherited = reissue_parent_scores(out, m, releases)
            params = propose_params(ident, m, manifest_digest, ns, scores=inherited or None)
        action_apply('propose_release', params, request_id_for('propose_release', params))
    if not verify(out / ident, root):
        refuse('verify_failed', ident)
    pub_params = {'search_release': obj_id('search_release', ident, ns)}
    if served is not None:
        pub_params['replaces'] = obj_id('search_release', served, ns)
    pub_req_id = request_id_for('publish_release', pub_params)
    action_validate('publish_release', pub_params, pub_req_id)
    write_pointer(out, ident, None)
    action_apply('publish_release', pub_params, pub_req_id)

def record_eval_walk(out, ident, eval_path=None, gold_path=None):
    if (eval_path is None) == (gold_path is None):
        refuse('usage', 'exactly one of --eval or --gold is required')
    read_manifest(out, ident)
    ev = obtain_eval(out, ident, eval_path, gold_path)
    scores = eval_scores(ev)
    missing = [f for f in SCORE_FIELDS if f not in scores]
    if missing:
        refuse('eval_incomplete', ', '.join(missing))
    ns = store_namespace()
    params = {'search_release': obj_id('search_release', ident, ns), **scores}
    action_apply('record_release_eval', params, request_id_for('record_release_eval', params))

def rollback_walk(out, ident, reason, root):
    if not HEX.fullmatch(ident):
        refuse('release_id', 'invalid release id')
    old = pointer(out)
    if old and old.get('not_after') is not None:
        refuse('replica_pointer', 'pointer has not_after')
    ns = store_namespace()
    releases, served = store_releases()
    info = releases.get(ident)
    if info and info['status'] == 'rolled_back':
        target = info['replaces']
        if target and served == target:
            if old and old['release_id'] not in (ident, target):
                refuse('pointer_differs', f"pointer is {old['release_id']}, expected {target}")
            if not old or old['release_id'] != target:
                if not verify(out / target, root):
                    refuse('verify_failed', target)
                write_pointer(out, target, None)
            return
        refuse('not_served', f'{ident} is not the served release')
    if served != ident:
        refuse('not_served', f'{ident} is not the served release')
    target = info['replaces'] if info else None
    if not target:
        refuse('no_previous', f'{ident} replaces no release')
    if old and old['release_id'] not in (ident, target):
        refuse('pointer_differs', f"pointer is {old['release_id']}, expected {ident}")
    if not verify(out / target, root):
        refuse('verify_failed', target)
    params = {'search_release': obj_id('search_release', ident, ns), 'reason': reason}
    req_id = request_id_for('rollback_release', params)
    action_validate('rollback_release', params, req_id)
    write_pointer(out, target, None)
    action_apply('rollback_release', params, req_id)

def reissue_from_manifest(out, ident, withdrawn, quiet=False, root=None):
    m, _ = read_manifest(out, ident)
    if digest(out / ident / 'index.sqlite') != m['index']['sha256']:
        refuse('verify_failed', ident)
    m['parent'] = ident
    m['withdrawn'] = withdrawn
    return publish(out, m, out / ident / 'index.sqlite', link=True, quiet=quiet, root=root)

def ruling_walk(out, kind, item, reason, root):
    old = pointer(out)
    if not old:
        refuse('no_current', 'no current release')
    if old.get('not_after') is not None:
        refuse('replica_pointer', 'pointer has not_after')
    ident = old['release_id']
    m, _ = read_manifest(out, ident)
    ns = store_namespace()
    open_rulings = fn_withdrawn_items()
    if kind == 'withdraw':
        if not any(r['item'] == item for r in open_rulings):
            params = {'publication': obj_id('publication', item, ns), 'reason': reason}
            action_apply('withdraw_publication', params, request_id_for('withdraw_publication', params))
            open_rulings = fn_withdrawn_items()
    else:
        matching = [r for r in open_rulings if r['item'] == item]
        if matching:
            for r in matching:
                params = {'publication_ruling': obj_id('publication_ruling', r['ruling'], ns), 'reason': reason}
                action_apply('restore_publication', params, request_id_for('restore_publication', params))
            open_rulings = fn_withdrawn_items()
    desired = store_rulings_list(open_rulings, root, m['corpus_commit'])
    if m['withdrawn'] == desired:
        target = ident
    else:
        _, served = store_releases()
        if served is not None and ident != served:
            refuse('pointer_differs', f'pointer is {ident}, store serves {served}')
        target = reissue_from_manifest(out, ident, desired, quiet=True, root=root)
    publish_walk(out, target, root)

def main():
    default_out = default_releases()
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='command', required=True)
    b = sub.add_parser('build'); b.add_argument('--index', required=True); b.add_argument('--out', default=default_out); b.add_argument('--corpus', default=str(ROOT)); b.add_argument('--eval'); b.add_argument('--parent'); b.add_argument('--rulings'); b.add_argument('--built-at')
    v = sub.add_parser('verify'); v.add_argument('release'); v.add_argument('--corpus', default=str(ROOT))
    s = sub.add_parser('switch'); s.add_argument('releases', nargs='?', default=default_out); s.add_argument('id'); s.add_argument('--corpus', default=str(ROOT)); s.add_argument('--not-after')
    r = sub.add_parser('rollback'); r.add_argument('releases', nargs='?', default=default_out); r.add_argument('--release'); r.add_argument('--reason'); r.add_argument('--corpus', default=str(ROOT))
    q = sub.add_parser('reissue'); q.add_argument('releases', nargs='?', default=default_out); q.add_argument('--rulings'); q.add_argument('--corpus', default=str(ROOT))
    t = sub.add_parser('status'); t.add_argument('releases', nargs='?', default=default_out); t.add_argument('--json', action='store_true'); t.add_argument('--now'); t.add_argument('--corpus', default=str(ROOT))
    pub = sub.add_parser('publish'); pub.add_argument('releases', nargs='?', default=default_out); pub.add_argument('id'); pub.add_argument('--eval'); pub.add_argument('--gold'); pub.add_argument('--corpus', default=str(ROOT))
    reval = sub.add_parser('record-eval'); reval.add_argument('releases', nargs='?', default=default_out); reval.add_argument('id'); reval.add_argument('--eval'); reval.add_argument('--gold'); reval.add_argument('--corpus', default=str(ROOT))
    rec = sub.add_parser('reconcile'); rec.add_argument('releases', nargs='?', default=default_out); rec.add_argument('--corpus', default=str(ROOT))
    w = sub.add_parser('withdraw'); w.add_argument('releases', nargs='?', default=default_out); w.add_argument('item'); w.add_argument('--reason', required=True); w.add_argument('--corpus', default=str(ROOT))
    rst = sub.add_parser('restore'); rst.add_argument('releases', nargs='?', default=default_out); rst.add_argument('item'); rst.add_argument('--reason', required=True); rst.add_argument('--corpus', default=str(ROOT))
    a = p.parse_args()
    try:
        if a.command == 'build':
            if a.parent is not None and not HEX.fullmatch(a.parent): refuse('release_id', 'invalid parent')
            build(a)
        elif a.command == 'verify':
            return 0 if verify(Path(a.release), Path(a.corpus)) else 1
        elif a.command == 'switch':
            switch(Path(a.releases), a.id, Path(a.corpus), a.not_after)
        elif a.command == 'publish':
            publish_walk(Path(a.releases), a.id, Path(a.corpus).resolve(), eval_path=a.eval, gold_path=a.gold)
        elif a.command == 'record-eval':
            record_eval_walk(Path(a.releases), a.id, eval_path=a.eval, gold_path=a.gold)
        elif a.command == 'reconcile':
            out = Path(a.releases); old = pointer(out)
            if not old: refuse('no_current', 'no current release')
            if old.get('not_after') is not None: refuse('replica_pointer', 'pointer has not_after')
            publish_walk(out, old['release_id'], Path(a.corpus).resolve())
        elif a.command == 'withdraw':
            ruling_walk(Path(a.releases), 'withdraw', a.item, a.reason, Path(a.corpus).resolve())
        elif a.command == 'restore':
            ruling_walk(Path(a.releases), 'restore', a.item, a.reason, Path(a.corpus).resolve())
        elif a.command == 'rollback':
            if a.release is not None:
                if not a.reason: refuse('reason_required', '--reason is required with --release')
                rollback_walk(Path(a.releases), a.release, a.reason, Path(a.corpus).resolve())
            else:
                if a.reason is not None: refuse('release_required', '--reason requires --release')
                out = Path(a.releases); old = pointer(out)
                if not old or not old.get('previous'): refuse('no_previous', 'no previous release')
                switch(out, old['previous'], Path(a.corpus), old['not_after'])
        elif a.command == 'reissue':
            out = Path(a.releases); old = pointer(out)
            if not old: refuse('no_current', 'no current release')
            ident = old['release_id']
            if not HEX.fullmatch(ident): refuse('release_id', 'invalid current id')
            if a.rulings is not None:
                reissue_from_manifest(out, ident, rulings(a.rulings), root=Path(a.corpus).resolve())
            else:
                if old.get('not_after') is not None: refuse('replica_pointer', 'pointer has not_after')
                m, _ = read_manifest(out, ident)
                desired = store_rulings_list(fn_withdrawn_items(), Path(a.corpus).resolve(), m['corpus_commit'])
                reissue_from_manifest(out, ident, desired, root=Path(a.corpus).resolve())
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
            if old and expiry is None and Path(store_dir()).is_dir():
                _, served = store_releases()
                open_rulings = fn_withdrawn_items()
                item_rows, by_item = corpus_items_at(Path(a.corpus).resolve(), m['corpus_commit'])
                open_pairs = {(r['item'], r['ruling']) for r in open_rulings}
                served_pairs = {(w['item'], w['ruling']) for w in m['withdrawn']}
                ruled_items = {r['item'] for r in open_rulings}
                result['store_served'] = served
                result['rulings_unserved'] = sorted(
                    [{'item': r['item'], 'ruling': r['ruling']} for r in open_rulings if (r['item'], r['ruling']) not in served_pairs],
                    key=lambda x: (x['item'], x['ruling']),
                )
                result['rulings_closed'] = sorted(
                    [{'item': w['item'], 'ruling': w['ruling']} for w in m['withdrawn'] if (w['item'], w['ruling']) not in open_pairs],
                    key=lambda x: (x['item'], str(x['ruling'])),
                )
                result['rulings_unknown'] = sorted({r['item'] for r in open_rulings if r['item'] not in by_item})
                result['duplicates'] = sorted(
                    [{'item': row['item'], 'path': row['path'], 'duplicate_of': row['duplicate_of']}
                     for row in item_rows if row.get('duplicate_of') in ruled_items],
                    key=lambda x: (x['item'], x['path']),
                )
            print(json.dumps(result, sort_keys=True) if a.json else '\n'.join(f'{k}: {v}' for k, v in result.items()))
    except Refusal as e:
        print(f'release: {e}', file=sys.stderr); return 2
    except (OSError, ValueError, KeyError, TypeError, sqlite3.Error) as e:
        print(f'release: error: {e}', file=sys.stderr); return 2
    return 0

if __name__ == '__main__':
    sys.exit(main())
