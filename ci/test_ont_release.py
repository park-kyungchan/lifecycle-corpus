"""Ontology-governed release walks and citation recording tests."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
RELEASE_TOOL = ROOT / 'tools/release.py'
CITE_TOOL = ROOT / 'tools/cite.py'

FAKE_ONT_BODY = r'''#!/usr/bin/env python3
import hashlib
import json
import os
from pathlib import Path
import sys


def bump_calls():
    path = os.environ.get('CORPUS_ONT_COUNT_FILE')
    if not path:
        return
    p = Path(path)
    n = int(p.read_text()) if p.exists() else 0
    p.write_text(str(n + 1))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'))


def out_ok(obj):
    obj = dict(obj)
    obj['status'] = 'ok'
    print(json.dumps(obj, sort_keys=True, ensure_ascii=False))
    return 0


def out_refused(code, rule, **extra):
    obj = {'status': 'refused', 'code': code, 'rule': rule}
    obj.update(extra)
    print(json.dumps(obj, sort_keys=True, ensure_ascii=False))
    return 2


def load_state(store):
    p = Path(store) / 'fake_store.json'
    if p.exists():
        return json.loads(p.read_text(encoding='utf-8'))
    return {
        'namespace': {'instance': 'scratch', 'account': 'test'},
        'publications': {},
        'search_releases': {},
        'publication_rulings': {},
        'citations': {},
        'requests': {},
        'log': [],
        'ruling_seq': 0,
    }


def save_state(store, state):
    p = Path(store) / 'fake_store.json'
    tmp = Path(store) / '.fake_store.tmp'
    tmp.write_text(json.dumps(state, sort_keys=True, ensure_ascii=False), encoding='utf-8')
    os.replace(tmp, p)


def obj_entry(otype, ns, key, props):
    return {
        'id': {'object_type': otype, 'namespace': ns, 'native_key': key},
        'head': {'fields': {k: {'value': v} for k, v in props.items() if v is not None}},
    }


def served_release(state):
    rels = state['search_releases']
    published = {k for k, v in rels.items() if v.get('status') == 'published'}
    replaced = set()
    for k in published:
        rep = rels[k].get('replaces')
        if isinstance(rep, dict):
            replaced.add(rep.get('native_key'))
        elif isinstance(rep, str):
            replaced.add(rep)
    rem = published - replaced
    return next(iter(rem)) if len(rem) == 1 else None


def check_ref(val, expected_type, ns):
    if not isinstance(val, dict):
        return None
    if val.get('object_type') != expected_type:
        return None
    if val.get('namespace') != ns:
        return None
    key = val.get('native_key')
    return key if isinstance(key, str) and key else None


def validate_action(state, action_type, params, role, client):
    if client != 'corpus-release':
        return out_refused('not_granted', 'client must be corpus-release')
    expected_role = 'corpus_intake' if action_type in ('propose_release', 'record_citation') else 'corpus_steward'
    if role != expected_role:
        return out_refused('not_granted', f'action {action_type} requires role {expected_role}')
    ns = state['namespace']
    if action_type == 'propose_release':
        allowed = {
            'search_release', 'manifest_digest', 'corpus_commit', 'recipe', 'parent',
            'sealed_documentation', 'sealed_writing', 'sealed_transcript',
            'authority_defects', 'eval_digest',
        }
        if not set(params) <= allowed:
            return out_refused('invalid_parameter', f'unknown parameters: {sorted(set(params) - allowed)}')
        key = check_ref(params.get('search_release'), 'search_release', ns)
        if not key:
            return out_refused('invalid_parameter', 'invalid search_release id')
        for req in ('manifest_digest', 'corpus_commit', 'recipe'):
            if not isinstance(params.get(req), str) or not params.get(req):
                return out_refused('invalid_parameter', f'missing {req}')
        if 'parent' in params:
            pkey = check_ref(params['parent'], 'search_release', ns)
            if not pkey:
                return out_refused('invalid_parameter', 'invalid parent id')
            if pkey not in state['search_releases']:
                return out_refused('submission_criteria', 'parent missing', failed=[{'code': 'parent_missing', 'detail': pkey}])
        if key in state['search_releases']:
            return out_refused('submission_criteria', 'release exists', failed=[{'code': 'release_exists', 'detail': key}])
        return None

    if action_type == 'publish_release':
        if not set(params) <= {'search_release', 'replaces'}:
            return out_refused('invalid_parameter', 'unknown parameters')
        key = check_ref(params.get('search_release'), 'search_release', ns)
        if not key:
            return out_refused('invalid_parameter', 'invalid search_release id')
        rel = state['search_releases'].get(key)
        if not rel or rel.get('status') != 'proposed':
            return out_refused('submission_criteria', 'release not proposed', failed=[{'code': 'not_proposed', 'detail': key}])
        cur = served_release(state)
        rep_key = None
        if 'replaces' in params:
            rep_key = check_ref(params['replaces'], 'search_release', ns)
            if not rep_key:
                return out_refused('invalid_parameter', 'invalid replaces id')
        if cur is None:
            if rep_key is not None:
                return out_refused('submission_criteria', 'no served release to replace', failed=[{'code': 'unexpected_replaces', 'detail': rep_key}])
        else:
            if rep_key != cur:
                return out_refused('submission_criteria', 'replaces must be served release', failed=[{'code': 'replaces_not_served', 'detail': str(rep_key)}])
            prev = state['search_releases'][cur]
            for metric in ('sealed_documentation', 'sealed_writing', 'sealed_transcript'):
                if prev.get(metric) is not None and (rel.get(metric) is None or rel[metric] < prev[metric]):
                    return out_refused(
                        'submission_criteria',
                        f'{metric} failed release_gate',
                        failed=[{'code': 'release_gate_failed', 'detail': f'{metric} {rel.get(metric)} < {prev[metric]}'}],
                    )
            if prev.get('authority_defects') is not None and (rel.get('authority_defects') is None or rel['authority_defects'] > prev['authority_defects']):
                return out_refused(
                    'submission_criteria',
                    'authority_defects failed release_gate',
                    failed=[{'code': 'release_gate_failed', 'detail': f"authority_defects {rel.get('authority_defects')} > {prev['authority_defects']}"}],
                )
        return None

    if action_type == 'record_release_eval':
        required = {
            'search_release', 'sealed_documentation', 'sealed_writing',
            'sealed_transcript', 'authority_defects', 'eval_digest',
        }
        if set(params) != required:
            return out_refused('invalid_parameter', 'record_release_eval requires all eval fields')
        key = check_ref(params.get('search_release'), 'search_release', ns)
        if not key:
            return out_refused('invalid_parameter', 'invalid search_release id')
        for f in ('sealed_documentation', 'sealed_writing', 'sealed_transcript'):
            v = params.get(f)
            if not isinstance(v, int) or isinstance(v, bool) or not (0 <= v <= 1000):
                return out_refused('invalid_parameter', f'invalid {f}')
        ad = params.get('authority_defects')
        if not isinstance(ad, int) or isinstance(ad, bool) or ad < 0:
            return out_refused('invalid_parameter', 'invalid authority_defects')
        if not isinstance(params.get('eval_digest'), str) or not params['eval_digest']:
            return out_refused('invalid_parameter', 'invalid eval_digest')
        cur = served_release(state)
        if cur != key:
            return out_refused('submission_criteria', 'release is not the served release', failed=[{'code': 'not_the_served_release', 'detail': key}])
        rel = state['search_releases'][key]
        if any(rel.get(f) is not None for f in ('sealed_documentation', 'sealed_writing', 'sealed_transcript', 'authority_defects', 'eval_digest')):
            return out_refused('submission_criteria', 'eval already recorded', failed=[{'code': 'eval_already_recorded', 'detail': key}])
        return None

    if action_type == 'rollback_release':
        if set(params) != {'search_release', 'reason'}:
            return out_refused('invalid_parameter', 'rollback_release requires search_release and reason')
        key = check_ref(params.get('search_release'), 'search_release', ns)
        if not key or not isinstance(params.get('reason'), str) or not params['reason']:
            return out_refused('invalid_parameter', 'invalid rollback parameters')
        cur = served_release(state)
        if cur != key:
            return out_refused('submission_criteria', 'release is not served', failed=[{'code': 'not_served', 'detail': key}])
        rel = state['search_releases'][key]
        if not rel.get('replaces'):
            return out_refused('submission_criteria', 'release replaces nothing', failed=[{'code': 'no_previous', 'detail': key}])
        return None

    if action_type == 'withdraw_publication':
        if set(params) != {'publication', 'reason'}:
            return out_refused('invalid_parameter', 'withdraw_publication requires publication and reason')
        key = check_ref(params.get('publication'), 'publication', ns)
        if not key or not isinstance(params.get('reason'), str) or not params['reason']:
            return out_refused('invalid_parameter', 'invalid withdraw parameters')
        if key not in state['publications']:
            return out_refused('submission_criteria', 'publication not found', failed=[{'code': 'publication_missing', 'detail': key}])
        return None

    if action_type == 'restore_publication':
        if set(params) != {'publication_ruling', 'reason'}:
            return out_refused('invalid_parameter', 'restore_publication requires publication_ruling and reason')
        key = check_ref(params.get('publication_ruling'), 'publication_ruling', ns)
        if not key or not isinstance(params.get('reason'), str) or not params['reason']:
            return out_refused('invalid_parameter', 'invalid restore parameters')
        ruling = state['publication_rulings'].get(key)
        if not ruling or ruling.get('status') != 'open':
            return out_refused('submission_criteria', 'ruling not open', failed=[{'code': 'ruling_not_open', 'detail': key}])
        return None

    if action_type == 'record_citation':
        allowed = {'citation', 'pinned', 'quote_sha256', 'citing_file', 'citing_commit', 'last_verdict', 'publication'}
        required = {'citation', 'pinned', 'quote_sha256', 'citing_file', 'citing_commit', 'last_verdict'}
        if not required <= set(params) <= allowed:
            return out_refused('invalid_parameter', 'invalid record_citation parameters')
        key = check_ref(params.get('citation'), 'citation', ns)
        if not key:
            return out_refused('invalid_parameter', 'invalid citation id')
        for f in ('pinned', 'quote_sha256', 'citing_file', 'citing_commit', 'last_verdict'):
            if not isinstance(params.get(f), str) or not params[f]:
                return out_refused('invalid_parameter', f'invalid {f}')
        if 'publication' in params:
            pkey = check_ref(params['publication'], 'publication', ns)
            if not pkey or pkey not in state['publications']:
                return out_refused('submission_criteria', 'publication not found', failed=[{'code': 'publication_missing', 'detail': str(pkey)}])
        return None

    return out_refused('unknown_action', f'unknown action {action_type}')


def apply_mutation(state, action_type, params):
    ns = state['namespace']
    if action_type == 'propose_release':
        key = params['search_release']['native_key']
        rec = {
            'status': 'proposed',
            'manifest_digest': params['manifest_digest'],
            'corpus_commit': params['corpus_commit'],
            'recipe': params['recipe'],
            'replaces': None,
        }
        for opt in ('parent', 'sealed_documentation', 'sealed_writing', 'sealed_transcript', 'authority_defects', 'eval_digest'):
            if opt in params:
                rec[opt] = params[opt]
        state['search_releases'][key] = rec
    elif action_type == 'publish_release':
        key = params['search_release']['native_key']
        rec = state['search_releases'][key]
        rec['status'] = 'published'
        rec['replaces'] = params.get('replaces')
    elif action_type == 'record_release_eval':
        key = params['search_release']['native_key']
        rec = state['search_releases'][key]
        for field in ('sealed_documentation', 'sealed_writing', 'sealed_transcript', 'authority_defects', 'eval_digest'):
            rec[field] = params[field]
    elif action_type == 'rollback_release':
        key = params['search_release']['native_key']
        rec = state['search_releases'][key]
        rec['status'] = 'rolled_back'
        rec['rollback_reason'] = params['reason']
    elif action_type == 'withdraw_publication':
        state['ruling_seq'] += 1
        rkey = f"ruling-{state['ruling_seq']:04d}"
        state['publication_rulings'][rkey] = {
            'status': 'open',
            'publication': params['publication'],
            'reason': params['reason'],
        }
    elif action_type == 'restore_publication':
        rkey = params['publication_ruling']['native_key']
        state['publication_rulings'][rkey]['status'] = 'closed'
        state['publication_rulings'][rkey]['restore_reason'] = params['reason']
    elif action_type == 'record_citation':
        ckey = params['citation']['native_key']
        rec = {
            'pinned': params['pinned'],
            'quote_sha256': params['quote_sha256'],
            'citing_file': params['citing_file'],
            'citing_commit': params['citing_commit'],
            'last_verdict': params['last_verdict'],
        }
        if 'publication' in params:
            rec['publication'] = params['publication']
        state['citations'][ckey] = rec


def main():
    bump_calls()
    args = sys.argv[1:]
    store = None
    client = None
    pos = []
    i = 0
    while i < len(args):
        if args[i] == '--sql-store':
            store = args[i + 1]
            i += 2
        elif args[i] == '--client':
            client = args[i + 1]
            i += 2
        else:
            pos.append(args[i])
            i += 1
    if not store:
        return out_refused('invalid_argument', '--sql-store required')
    if os.environ.get('ONT_ROLE'):
        return out_refused('role_in_environment', 'ONT_ROLE must be unset')
    if os.environ.get('ONT_AGENT'):
        return out_refused('agent_in_environment', 'ONT_AGENT must be unset')
    raw_in = sys.stdin.read()
    body = json.loads(raw_in) if raw_in.strip() else {}
    state = load_state(store)
    ns = state['namespace']

    if pos == ['search']:
        otype = body.get('object_type')
        limit = body.get('limit') or 1000
        mapping = {
            'publication': state['publications'],
            'search_release': state['search_releases'],
            'publication_ruling': state['publication_rulings'],
            'citation': state['citations'],
        }
        if otype not in mapping:
            return out_refused('unavailable', f'unknown object type {otype}')
        objs = [obj_entry(otype, ns, k, v) for k, v in sorted(mapping[otype].items())][:limit]
        return out_ok({'result': {'objects': objs, 'continuation': None}})

    if pos == ['fn', 'withdrawn_items']:
        rows = []
        for rkey, r in sorted(state['publication_rulings'].items()):
            if r.get('status') != 'open':
                continue
            item = r['publication']['native_key']
            pub = state['publications'].get(item, {})
            rows.append({
                'item': item,
                'path': pub.get('path', ''),
                'ruling': rkey,
                'reason': r.get('reason', ''),
            })
        print(json.dumps({
            'answer': rows,
            'domain': 'corpus',
            'elapsed_ms': 0,
            'function': 'withdrawn_items',
        }, sort_keys=True, ensure_ascii=False))
        return 0

    if pos == ['log']:
        outcome = body.get('outcome')
        rows = [r for r in state['log'] if not outcome or r.get('outcome') == outcome]
        return out_ok({'result': {'rows': rows, 'continuation': None}})

    if pos in (['action', 'validate'], ['action', 'apply']):
        action_type = body.get('action_type')
        params = body.get('parameters') or {}
        role = body.get('role')
        req_id = body.get('request_id')
        if pos[1] == 'validate':
            err = validate_action(state, action_type, params, role, client)
            if err is not None:
                return err
            return out_ok({'result': {'valid': True}})
        crash = os.environ.get('CORPUS_ONT_CRASH')
        if crash == f'{action_type}:before':
            sys.stderr.write(f'simulated crash before {action_type}\n')
            return 137
        if req_id and req_id in state['requests']:
            prev = state['requests'][req_id]
            if prev['action_type'] == action_type and prev['digest'] == canonical(params):
                if crash == f'{action_type}:after':
                    sys.stderr.write(f'simulated crash after {action_type}\n')
                    return 137
                return out_ok({'already_applied': True, 'result': {'outcome': 'already_applied', 'already_applied': True}})
            return out_refused('request_id_reused', 'request_id reused with different body')
        err = validate_action(state, action_type, params, role, client)
        if err is not None:
            return err
        apply_mutation(state, action_type, params)
        if req_id:
            state['requests'][req_id] = {'action_type': action_type, 'digest': canonical(params)}
        state['log'].append({
            'seq': len(state['log']) + 1,
            'action_type': action_type,
            'outcome': 'applied',
            'request_id': req_id,
            'role': role,
        })
        save_state(store, state)
        if crash == f'{action_type}:after':
            sys.stderr.write(f'simulated crash after {action_type}\n')
            return 137
        return out_ok({'already_applied': False, 'result': {'outcome': 'applied', 'already_applied': False}})

    return out_refused('invalid_argument', f'unsupported command {pos}')


if __name__ == '__main__':
    sys.exit(main())
'''

REAL_ONT_WRAPPER = r'''#!/usr/bin/env python3
import json
import os
from pathlib import Path
import subprocess
import sys


def bump_calls():
    path = os.environ.get('CORPUS_ONT_COUNT_FILE')
    if not path:
        return
    p = Path(path)
    n = int(p.read_text()) if p.exists() else 0
    p.write_text(str(n + 1))


def main():
    bump_calls()
    real_ont = os.environ['CORPUS_REAL_ONT']
    args = sys.argv[1:]
    raw_in = sys.stdin.read()
    is_apply = 'action' in args and 'apply' in args
    action_type = None
    if is_apply and raw_in.strip():
        try:
            action_type = json.loads(raw_in).get('action_type')
        except ValueError:
            action_type = None
    crash = os.environ.get('CORPUS_ONT_CRASH')
    if is_apply and action_type and crash == f'{action_type}:before':
        sys.stderr.write(f'simulated crash before {action_type}\n')
        return 137
    p = subprocess.run([real_ont, *args], input=raw_in, text=True)
    if is_apply and action_type and crash == f'{action_type}:after' and p.returncode == 0:
        sys.stderr.write(f'simulated crash after {action_type}\n')
        return 137
    return p.returncode


if __name__ == '__main__':
    sys.exit(main())
'''


def _git(cwd, *args):
    subprocess.run(['/usr/bin/git', '-C', str(cwd), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def _sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _sealed_eval(score, gold_sha):
    hit = {'3': score, '5': score, '10': score}
    return {
        'authority': {'rows': 2, 'transcript_first': 0},
        'by_class': {
            'blog': {'hit_at': hit, 'n': 1},
            'documentation': {'hit_at': hit, 'n': 1},
            'transcript': {'hit_at': hit, 'n': 1},
        },
        'by_stratum': {'general': {'hit_at': hit, 'n': 2}},
        'gold_sha256': gold_sha,
        'hit_at': hit,
        'median_seconds': 0.01,
        'misses': 0,
        'mode': 'lexical',
        'n': 3,
        'release': None,
        'searched': 3,
        'unsearched': 0,
        'vector_db': None,
    }


def _rewrite_schema_sources(obj, palantir_items, anthropic_items, empty_items):
    if isinstance(obj, dict):
        return {k: _rewrite_schema_sources(v, palantir_items, anthropic_items, empty_items) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_rewrite_schema_sources(v, palantir_items, anthropic_items, empty_items) for v in obj]
    if isinstance(obj, str) and obj.endswith('items.jsonl'):
        if 'palantir' in obj:
            return str(palantir_items)
        if 'anthropic' in obj:
            return str(anthropic_items)
        return str(empty_items)
    return obj


class Scratch:
    def __init__(self, directory=None, schema=None):
        self._tmp = None
        if directory is None:
            self._tmp = tempfile.TemporaryDirectory()
            self.base = Path(self._tmp.name).resolve()
        else:
            self.base = Path(directory).resolve()
            self.base.mkdir(parents=True, exist_ok=True)
        self.corpus_path = self.base / 'corpus'
        self.corpus_path.mkdir()
        self.corpus = str(self.corpus_path)
        self.releases_path = self.base / 'releases'
        self.releases_path.mkdir()
        self.releases = str(self.releases_path)
        self.store_path = self.base / 'store'
        self.store_path.mkdir(mode=0o700)
        self.store = str(self.store_path)
        self.count_file = self.base / 'ont_calls.txt'
        self.count_file.write_text('0')
        self.schema = str(Path(schema).resolve()) if schema else None
        self.real_ont = shutil.which('ont') or '/usr/local/bin/ont'

        self.items = [
            'https://example.test/docs/a',
            'https://example.test/docs/b',
            'https://example.test/docs/c',
        ]
        self.late = 'https://example.test/docs/late'

        self._setup_corpus_and_releases()
        self._setup_citing()
        self._setup_ont()

    def _write_sums(self, paths):
        lines = []
        for rel in sorted(paths):
            sha = _sha256_bytes((self.corpus_path / rel).read_bytes())
            lines.append(f'{sha}  {rel}\n')
        (self.corpus_path / 'SHA256SUMS').write_text(''.join(lines), encoding='utf-8')

    def _item_row(self, item, path, sha, duplicate_of=None):
        return {
            'item': item,
            'area': 'palantir',
            'class': 'documentation',
            'path': path,
            'source': item,
            'title': Path(path).stem,
            'sha256': sha,
            'aliases': [],
            'publisher_state': None,
            'duplicate_of': duplicate_of,
            'time': 1704067200,
        }

    def _setup_corpus_and_releases(self):
        (self.corpus_path / 'tools').mkdir()
        (self.corpus_path / 'palantir/docs').mkdir(parents=True)
        (self.corpus_path / 'palantir/index').mkdir(parents=True)
        (self.corpus_path / 'anthropic/index').mkdir(parents=True)
        (self.corpus_path / 'anthropic/index/items.jsonl').write_text('', encoding='utf-8')
        (self.corpus_path / 'tools/build_embeddings.py').write_text(
            'VALID_ROOTS=("palantir",)\n'
            'def discover_files(root, roots):\n'
            '    return [("palantir", "palantir/docs/a.md", {}, {}),\n'
            '            ("palantir", "palantir/docs/b.md", {}, {}),\n'
            '            ("palantir", "palantir/docs/c.md", {}, {})]\n',
            encoding='utf-8',
        )
        doc_a = b'alpha line one\nalpha line two\n'
        doc_b = b'beta line one\nbeta line two\n'
        doc_c = b'gamma line one\ngamma line two\n'
        (self.corpus_path / 'palantir/docs/a.md').write_bytes(doc_a)
        (self.corpus_path / 'palantir/docs/b.md').write_bytes(doc_b)
        (self.corpus_path / 'palantir/docs/c.md').write_bytes(doc_c)
        sha_a, sha_b, sha_c = _sha256_bytes(doc_a), _sha256_bytes(doc_b), _sha256_bytes(doc_c)
        self._a_pin = sha_a[:12]

        rows1 = [
            self._item_row(self.items[0], 'palantir/docs/a.md', sha_a, duplicate_of=None),
            self._item_row(self.items[1], 'palantir/docs/b.md', sha_b, duplicate_of=self.items[0]),
            self._item_row(self.items[2], 'palantir/docs/c.md', sha_c, duplicate_of=None),
        ]
        (self.corpus_path / 'palantir/index/items.jsonl').write_text(
            ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows1),
            encoding='utf-8',
        )
        tracked1 = [
            'anthropic/index/items.jsonl',
            'palantir/docs/a.md',
            'palantir/docs/b.md',
            'palantir/docs/c.md',
            'palantir/index/items.jsonl',
            'tools/build_embeddings.py',
        ]
        self._write_sums(tracked1)
        _git(self.corpus_path, 'init', '-q')
        _git(self.corpus_path, 'config', 'user.name', 'Test')
        _git(self.corpus_path, 'config', 'user.email', 'test@example.invalid')
        _git(self.corpus_path, 'add', '.')
        _git(self.corpus_path, 'commit', '-qm', 'initial corpus')

        db_path = self.base / 'source.sqlite'
        conn = sqlite3.connect(db_path)
        conn.executescript(
            'PRAGMA journal_mode=WAL;'
            'CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);'
            'CREATE TABLE files(path TEXT, root TEXT, sha256 TEXT);'
            'CREATE TABLE chunks(path TEXT, source_class TEXT);'
        )
        conn.executemany(
            'INSERT INTO meta VALUES (?,?)',
            [('model', 'model'), ('dim', '3'), ('dtype', 'float16'), ('schema_version', '1'), ('updated_at', '2026-01-01T00:00:00Z')],
        )
        conn.executemany(
            'INSERT INTO files VALUES (?,?,?)',
            [
                ('palantir/docs/a.md', 'palantir', sha_a),
                ('palantir/docs/b.md', 'palantir', sha_b),
                ('palantir/docs/c.md', 'palantir', sha_c),
            ],
        )
        conn.executemany(
            'INSERT INTO chunks VALUES (?,?)',
            [
                ('palantir/docs/a.md', 'documentation'),
                ('palantir/docs/b.md', 'documentation'),
                ('palantir/docs/c.md', 'documentation'),
            ],
        )
        conn.commit()
        conn.close()

        gold_sha = _sha256_bytes(b'gold-fixture\n')
        eval_good = self.base / 'eval_good.json'
        eval_good.write_text(json.dumps(_sealed_eval(0.8, gold_sha), sort_keys=True), encoding='utf-8')
        eval_bad = self.base / 'eval_bad.json'
        eval_bad.write_text(json.dumps(_sealed_eval(0.7, gold_sha), sort_keys=True), encoding='utf-8')

        p1 = subprocess.run(
            [sys.executable, '-I', '-B', str(RELEASE_TOOL), 'build',
             '--index', str(db_path), '--out', self.releases, '--corpus', self.corpus,
             '--eval', str(eval_good)],
            check=True, capture_output=True, text=True,
        )
        self.release = p1.stdout.strip()

        p2 = subprocess.run(
            [sys.executable, '-I', '-B', str(RELEASE_TOOL), 'build',
             '--index', str(db_path), '--out', self.releases, '--corpus', self.corpus,
             '--eval', str(eval_bad), '--parent', self.release],
            check=True, capture_output=True, text=True,
        )
        self.worse = p2.stdout.strip()

        # Later commit adds the `late` item to items.jsonl
        doc_late = b'late line one\n'
        (self.corpus_path / 'palantir/docs/late.md').write_bytes(doc_late)
        sha_late = _sha256_bytes(doc_late)
        rows2 = rows1 + [self._item_row(self.late, 'palantir/docs/late.md', sha_late, duplicate_of=None)]
        (self.corpus_path / 'palantir/index/items.jsonl').write_text(
            ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows2),
            encoding='utf-8',
        )
        self._write_sums(tracked1 + ['palantir/docs/late.md'])
        _git(self.corpus_path, 'add', '.')
        _git(self.corpus_path, 'commit', '-qm', 'add late item')
        self._all_item_rows = rows2

    def _setup_citing(self):
        repo = self.base / 'citing_repo'
        repo.mkdir()
        doc = repo / 'note.md'
        doc.write_text(
            f'Pinned: palantir/docs/a.md:1-1@{self._a_pin}\n'
            f'Unpinned: palantir/docs/b.md:1\n',
            encoding='utf-8',
        )
        _git(repo, 'init', '-q')
        _git(repo, 'config', 'user.name', 'Test')
        _git(repo, 'config', 'user.email', 'test@example.invalid')
        _git(repo, 'add', '.')
        _git(repo, 'commit', '-qm', 'cite fixture')
        self.citing_repo = repo
        self.citing = str(doc)

    def _setup_ont(self):
        if self.schema is None:
            ont_path = self.base / 'fake-ont'
            body = FAKE_ONT_BODY.replace('#!/usr/bin/env python3', f'#!{sys.executable}', 1)
            ont_path.write_text(body, encoding='utf-8')
            os.chmod(ont_path, 0o755)
            self.ont = str(ont_path)
            state = {
                'namespace': {'instance': 'scratch', 'account': 'test'},
                'publications': {
                    r['item']: {'path': r['path'], 'area': r['area'], 'class': r['class'], 'sha256': r['sha256']}
                    for r in self._all_item_rows
                },
                'search_releases': {},
                'publication_rulings': {},
                'citations': {},
                'requests': {},
                'log': [],
                'ruling_seq': 0,
            }
            (self.store_path / 'fake_store.json').write_text(json.dumps(state, sort_keys=True), encoding='utf-8')
        else:
            ont_path = self.base / 'real-ont'
            body = REAL_ONT_WRAPPER.replace('#!/usr/bin/env python3', f'#!{sys.executable}', 1)
            ont_path.write_text(body, encoding='utf-8')
            os.chmod(ont_path, 0o755)
            self.ont = str(ont_path)

            src_schema = json.loads(Path(self.schema).read_text(encoding='utf-8'))
            empty_items = self.base / 'empty_items.jsonl'
            empty_items.write_text('', encoding='utf-8')
            rewritten = _rewrite_schema_sources(
                src_schema,
                self.corpus_path / 'palantir/index/items.jsonl',
                self.corpus_path / 'anthropic/index/items.jsonl',
                empty_items,
            )
            local_schema = self.base / 'corpus.schema.json'
            local_schema.write_text(json.dumps(rewritten, indent=2), encoding='utf-8')
            roles_candidate = Path(self.schema).resolve().parent / 'corpus/roles.json'
            if not roles_candidate.is_file():
                raise FileNotFoundError(f'missing corpus roles file: {roles_candidate}')
            dst = self.store_path / 'roles.json'
            shutil.copyfile(roles_candidate, dst)
            os.chmod(dst, 0o600)
            clean_env = {k: v for k, v in os.environ.items() if k not in ('ONT_ROLE', 'ONT_AGENT')}
            subprocess.run(
                [self.real_ont, '--sql-store', self.store, 'schema', 'install', str(local_schema)],
                check=True, capture_output=True, text=True, env=clean_env,
            )
            subprocess.run(
                [self.real_ont, '--sql-store', self.store, 'index'],
                check=True, capture_output=True, text=True, env=clean_env,
            )

    def _tool_env(self, crash=None):
        env = dict(os.environ)
        env['ONT'] = self.ont
        env['CORPUS_STORE'] = self.store
        env['CORPUS_RELEASES'] = self.releases
        env['CORPUS_ONT_COUNT_FILE'] = str(self.count_file)
        env['CORPUS_REAL_ONT'] = self.real_ont
        # Deliberately populate ONT_ROLE and ONT_AGENT to verify tools strip them.
        env['ONT_ROLE'] = 'should_be_unset'
        env['ONT_AGENT'] = 'should_be_unset'
        if crash:
            env['CORPUS_ONT_CRASH'] = crash
        else:
            env.pop('CORPUS_ONT_CRASH', None)
        return env

    def _direct_ont(self, args, payload):
        env = {k: v for k, v in os.environ.items() if k not in ('ONT_ROLE', 'ONT_AGENT', 'CORPUS_ONT_COUNT_FILE', 'CORPUS_ONT_CRASH')}
        exe = self.ont if self.schema is None else self.real_ont
        p = subprocess.run(
            [exe, '--sql-store', self.store, *args],
            input=json.dumps(payload),
            check=True, capture_output=True, text=True, env=env,
        )
        return json.loads(p.stdout)

    def run(self, *args, crash=None):
        cmd = [sys.executable, '-I', '-B', str(RELEASE_TOOL), *map(str, args), '--corpus', self.corpus]
        return subprocess.run(cmd, capture_output=True, text=True, env=self._tool_env(crash=crash))

    def cite(self, *args):
        cmd = [sys.executable, '-I', '-B', str(CITE_TOOL), '--corpus', self.corpus, *map(str, args)]
        return subprocess.run(cmd, capture_output=True, text=True, env=self._tool_env())

    def pointer(self):
        p = self.releases_path / 'current.json'
        if not p.exists():
            return None
        return json.loads(p.read_text(encoding='utf-8'))['release_id']

    def manifest(self, id=None):
        ident = id or self.pointer()
        return json.loads((self.releases_path / ident / 'manifest.json').read_text(encoding='utf-8'))

    def status(self):
        p = self.run('status', '--json')
        if p.returncode != 0:
            raise AssertionError(f'status failed ({p.returncode}): {p.stderr}')
        return json.loads(p.stdout)

    def applied(self):
        rows = []
        cont = None
        while True:
            req = {'outcome': 'applied', 'limit': 1000}
            if cont is not None:
                req['continuation'] = cont
            resp = self._direct_ont(['log'], req)
            res = resp.get('result') if isinstance(resp.get('result'), dict) else resp
            rows.extend(res.get('rows') or [])
            cont = res.get('continuation')
            if not cont:
                break
        if len(rows) >= 2:
            for key in ('seq', 'id', 'log_id'):
                if isinstance(rows[0].get(key), int) and isinstance(rows[-1].get(key), int):
                    rows.sort(key=lambda r: r[key])
                    break
            else:
                for key in ('at', 'recorded_at', 'timestamp'):
                    if key in rows[0] and key in rows[-1] and rows[0][key] > rows[-1][key]:
                        rows.reverse()
                        break
        return [r['action_type'] for r in rows]

    def served(self):
        by_key = {}
        cont = None
        while True:
            req = {'object_type': 'search_release', 'limit': 1000}
            if cont is not None:
                req['continuation'] = cont
            resp = self._direct_ont(['search'], req)
            res = resp.get('result') if isinstance(resp.get('result'), dict) else resp
            for obj in res.get('objects') or []:
                key = obj['id']['native_key']
                fields = (obj.get('head') or {}).get('fields') or {}
                st = fields.get('status')
                status = st.get('value') if isinstance(st, dict) else st
                rep = fields.get('replaces')
                rep_v = rep.get('value') if isinstance(rep, dict) else rep
                rep_k = rep_v.get('native_key') if isinstance(rep_v, dict) else rep_v
                by_key[key] = {'status': status, 'replaces': rep_k}
            cont = res.get('continuation')
            if not cont:
                break
        published = {k for k, v in by_key.items() if v['status'] == 'published'}
        replaced = {by_key[k]['replaces'] for k in published if by_key[k]['replaces']}
        rem = published - replaced
        return next(iter(rem)) if len(rem) == 1 else None

    def calls(self):
        return int(self.count_file.read_text())

    def close(self):
        if self._tmp is not None:
            self._tmp.cleanup()
            self._tmp = None


def scratch(directory=None, schema=None):
    return Scratch(directory=directory, schema=schema)


class OntReleaseCases:
    schema = None

    def make_scratch(self):
        x = scratch(schema=self.schema)
        self.addCleanup(x.close)
        return x

    def test_publish_crash_walk_reconcile_and_eval_regression(self):
        x = self.make_scratch()
        r = x.release
        self.assertNotEqual(x.run('publish', r, crash='propose_release:after').returncode, 0)
        self.assertIsNone(x.pointer())
        self.assertNotEqual(x.run('publish', r, crash='publish_release:before').returncode, 0)
        self.assertEqual((x.pointer(), x.served()), (r, None))
        self.assertNotEqual(x.run('reconcile', crash='publish_release:after').returncode, 0)
        self.assertEqual(x.run('reconcile').returncode, 0)
        self.assertEqual(x.run('publish', r).returncode, 0)
        worse = x.run('publish', x.worse)
        self.assertEqual(worse.returncode, 2)
        self.assertIn('release:', worse.stderr)
        self.assertEqual((x.pointer(), x.served()), (r, r))
        self.assertEqual(x.applied(), ['propose_release', 'publish_release', 'propose_release'])

    def test_withdraw_crash_walk_and_unserved_status(self):
        x = self.make_scratch()
        r = x.release
        i = x.items[0]
        self.assertEqual(x.run('publish', r).returncode, 0)
        self.assertNotEqual(x.run('withdraw', i, '--reason', 'w', crash='withdraw_publication:after').returncode, 0)
        self.assertEqual([u['item'] for u in x.status()['rulings_unserved']], [i])
        self.assertNotEqual(x.run('withdraw', i, '--reason', 'w', crash='publish_release:before').returncode, 0)
        self.assertEqual(x.run('withdraw', i, '--reason', 'w').returncode, 0)
        m = x.manifest()
        self.assertEqual(m['parent'], r)
        self.assertEqual(m['withdrawn'][0]['item'], i)
        self.assertEqual(x.status()['rulings_unserved'], [])
        self.assertEqual(x.served(), x.pointer())
        self.assertEqual(x.applied().count('withdraw_publication'), 1)

    def test_restore_duplicates_and_late_unknown(self):
        x = self.make_scratch()
        r = x.release
        i = x.items[0]
        self.assertEqual(x.run('publish', r).returncode, 0)
        self.assertEqual(x.run('withdraw', i, '--reason', 'z').returncode, 0)
        n = x.pointer()
        d = x.status()['duplicates']
        self.assertEqual(d[0]['item'], x.items[1])
        self.assertEqual(d[0]['duplicate_of'], i)
        self.assertEqual(x.run('restore', i, '--reason', 'z').returncode, 0)
        self.assertEqual(x.run('restore', i, '--reason', 'z').returncode, 0)
        m = x.manifest()
        self.assertEqual((m['parent'], m['withdrawn'], x.served(), x.applied().count('restore_publication')), (n, [], x.pointer(), 1))
        p = x.run('withdraw', x.late, '--reason', 'z')
        self.assertEqual(p.returncode, 2)
        self.assertIn('ruled_item_unknown', p.stderr)
        self.assertIn(x.late, p.stderr)
        self.assertEqual(x.status()['rulings_unknown'], [x.late])

    def test_rollback_crash_walk_idempotency_and_no_previous(self):
        x = self.make_scratch()
        r = x.release
        self.assertEqual(x.run('publish', r).returncode, 0)
        self.assertEqual(x.run('withdraw', x.items[2], '--reason', 'w').returncode, 0)
        n = x.pointer()
        self.assertNotEqual(n, r)
        self.assertNotEqual(x.run('rollback', '--release', n, '--reason', 'bad', crash='rollback_release:before').returncode, 0)
        self.assertEqual((x.pointer(), x.served()), (r, n))
        self.assertEqual(x.run('rollback', '--release', n, '--reason', 'bad').returncode, 0)
        self.assertEqual(x.run('rollback', '--release', n, '--reason', 'bad').returncode, 0)
        self.assertEqual((x.pointer(), x.served(), x.applied().count('rollback_release')), (r, r, 1))
        refused = x.run('rollback', '--release', r, '--reason', 'bad')
        self.assertEqual(refused.returncode, 2)
        self.assertIn('no_previous', refused.stderr)

    def test_cite_record_idempotency_committed_check_and_offline_isolation(self):
        x = self.make_scratch()
        r = x.release
        n = x.calls()
        p = x.cite('check', x.citing)
        q = x.run('verify', x.releases + '/' + r)
        self.assertEqual((p.returncode, q.returncode, x.calls()), (0, 0, n), p.stderr + q.stdout)

        # Uncommitted file must fail with exit 2 and 0 ont calls
        dirty = x.citing_repo / 'dirty.md'
        dirty.write_text(Path(x.citing).read_text(encoding='utf-8'), encoding='utf-8')
        bad = x.cite('check', '--record', str(dirty))
        self.assertEqual((bad.returncode, x.calls()), (2, n))

        first = x.cite('check', '--record', '--json', x.citing)
        self.assertEqual(first.returncode, 0, first.stderr)
        j1 = json.loads(first.stdout)
        self.assertEqual(j1['recorded'], {'applied': 1, 'already_applied': 0, 'skipped': 1})

        second = x.cite('check', '--record', '--json', x.citing)
        self.assertEqual(second.returncode, 0, second.stderr)
        j2 = json.loads(second.stdout)
        self.assertEqual(j2['recorded'], {'applied': 0, 'already_applied': 1, 'skipped': 1})
        self.assertEqual(x.applied(), ['record_citation'])

        text_run = x.cite('check', '--record', x.citing)
        self.assertEqual(text_run.returncode, 0, text_run.stderr)
        self.assertIn('recorded', text_run.stdout.strip().splitlines()[-1])

    def test_reissue_without_rulings_and_offline_commands_never_call_ont(self):
        x = self.make_scratch()
        r = x.release
        self.assertEqual(x.run('publish', r).returncode, 0)
        self.assertNotEqual(x.run('withdraw', x.items[0], '--reason', 'w', crash='withdraw_publication:after').returncode, 0)
        reissued = x.run('reissue')
        self.assertEqual(reissued.returncode, 0, reissued.stderr)
        new_id = reissued.stdout.strip()
        self.assertEqual(x.pointer(), r)
        self.assertEqual(x.manifest(new_id)['withdrawn'][0]['item'], x.items[0])

        # Offline commands call no ont
        n = x.calls()
        rulings_file = x.base / 'manual.jsonl'
        rulings_file.write_text(
            json.dumps({'item': x.items[0], 'path': 'palantir/docs/a.md', 'ruling': 'r1', 'reason': 'manual'}) + '\n',
            encoding='utf-8',
        )
        self.assertEqual(x.run('reissue', '--rulings', str(rulings_file)).returncode, 0)
        self.assertEqual(x.run('switch', new_id, '--not-after', '2026-12-31T00:00:00Z').returncode, 0)
        st_replica = x.run('status', '--json')
        self.assertEqual(st_replica.returncode, 0)
        self.assertNotIn('store_served', json.loads(st_replica.stdout))
        self.assertEqual(x.run('rollback').returncode, 0)
        self.assertEqual(x.calls(), n)

        # Replica pointer refuses governed publish/reconcile/withdraw
        p_rep = x.run('reconcile')
        self.assertEqual(p_rep.returncode, 2)
        self.assertIn('replica_pointer', p_rep.stderr)

    def test_rulings_closed_rewithdrawal_and_pointer_guards(self):
        x = self.make_scratch()
        r = x.release
        i = x.items[0]
        self.assertEqual(x.run('publish', r).returncode, 0)
        self.assertEqual(x.run('withdraw', i, '--reason', 'first').returncode, 0)
        self.assertNotEqual(x.run('restore', i, '--reason', 'undo', crash='restore_publication:after').returncode, 0)
        st = x.status()
        self.assertEqual([c['item'] for c in st['rulings_closed']], [i])
        self.assertEqual(x.run('restore', i, '--reason', 'undo').returncode, 0)
        self.assertEqual(x.status()['rulings_closed'], [])
        # Re-withdrawal of a previously restored item must succeed with a fresh request_id
        self.assertEqual(x.run('withdraw', i, '--reason', 'second').returncode, 0)
        self.assertEqual(x.applied().count('withdraw_publication'), 2)
        # Rollback of non-served release is refused and leaves pointer unchanged
        before_ptr = (x.releases_path / 'current.json').read_bytes()
        bad_rb = x.run('rollback', '--release', r, '--reason', 'not served')
        self.assertEqual(bad_rb.returncode, 2)
        self.assertIn('not_served', bad_rb.stderr)
        self.assertEqual((x.releases_path / 'current.json').read_bytes(), before_ptr)
        # Pointer mismatch refuses publish without changing pointer
        self.assertEqual(x.run('switch', x.worse).returncode, 0)
        before_worse = (x.releases_path / 'current.json').read_bytes()
        mismatch = x.run('publish', r)
        self.assertEqual(mismatch.returncode, 2)
        self.assertIn('pointer_differs', mismatch.stderr)
        self.assertEqual((x.releases_path / 'current.json').read_bytes(), before_worse)


class FakeOntReleaseTest(OntReleaseCases, unittest.TestCase):
    schema = None

    def test_store_not_indexed_and_missing_store_status(self):
        x = self.make_scratch()
        # Clear publications in fake store
        p = Path(x.store) / 'fake_store.json'
        st = json.loads(p.read_text(encoding='utf-8'))
        st['publications'] = {}
        p.write_text(json.dumps(st), encoding='utf-8')
        res = x.run('publish', x.release)
        self.assertEqual(res.returncode, 2)
        self.assertIn('store_not_indexed', res.stderr)
        self.assertIsNone(x.pointer())

        # Remove store directory: status with pointer without not_after calls no ont
        self.assertEqual(x.run('switch', x.release).returncode, 0)
        shutil.rmtree(x.store)
        n = x.calls()
        st_out = x.run('status', '--json')
        self.assertEqual(st_out.returncode, 0, st_out.stderr)
        self.assertEqual(x.calls(), n)
        self.assertNotIn('store_served', json.loads(st_out.stdout))


@unittest.skipUnless(os.environ.get('CORPUS_ONT_SCHEMA'), 'CORPUS_ONT_SCHEMA is not set')
class RealOntReleaseTest(OntReleaseCases, unittest.TestCase):
    @property
    def schema(self):
        return os.environ['CORPUS_ONT_SCHEMA']


if __name__ == '__main__':
    unittest.main()
