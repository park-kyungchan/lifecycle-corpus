#!/usr/bin/env python3
"""Pin and resolve corpus citations without changing the corpus or Git state."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

FORM = re.compile(r'(?P<path>[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+\.md):(?P<a>[0-9]+)(?:-(?P<b>[0-9]+))?(?:@(?P<pin>[0-9a-f]{12}))?')


def digest(data):
    return hashlib.sha256(data).hexdigest()[:12]


def parse(value):
    m = FORM.match(value)
    if not m or (m.end() != len(value) and
                 (m.group('pin') is None or not re.fullmatch(r'[0-9a-f]+', value[m.end():]))):
        raise ValueError('invalid citation')
    path, a, b, pin = m.group('path', 'a', 'b', 'pin')
    parts = path.split('/')
    if any(p in ('', '.', '..') for p in parts) or int(a) < 1 or int(b or a) < int(a):
        raise ValueError('invalid citation')
    return path, int(a), int(b or a), pin


def lines(data):
    parts = data.split(b'\n')
    if parts[-1] == b'':
        parts.pop()
    return [part.decode('utf-8', errors='replace') for part in parts]


class Corpus:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0', GIT_OPTIONAL_LOCKS='0')
        self.git_repo = self.git('rev-parse', '--show-toplevel') == str(self.root).encode()
        self.former = {}
        self.aliases = {}
        self.items_by_path = {}
        self.history_cache = {}
        for manifest in sorted(self.root.glob('*/index/manifest.jsonl')):
            try:
                for line in manifest.read_text(encoding='utf-8').splitlines():
                    record = json.loads(line)
                    current = record.get('path')
                    old = record.get('former', [])
                    if isinstance(current, str) and isinstance(old, list):
                        self.aliases[current] = [p for p in old if isinstance(p, str)]
                        for p in self.aliases[current]:
                            self.former[p] = current
            except (OSError, ValueError, AttributeError):
                continue
        for items in sorted(self.root.glob('*/index/items.jsonl')):
            try:
                for line in items.read_text(encoding='utf-8').splitlines():
                    if not line.strip():
                        continue
                    record = json.loads(line)
                    item = record.get('item')
                    path = record.get('path')
                    if isinstance(item, str) and isinstance(path, str):
                        self.items_by_path[path] = item
            except (OSError, ValueError, AttributeError):
                continue

    def item_for(self, path, present=None):
        if path in self.items_by_path:
            return self.items_by_path[path]
        if present and present in self.items_by_path:
            return self.items_by_path[present]
        return None

    def git(self, *args):
        try:
            result = subprocess.run(['/usr/bin/git', '-C', str(self.root), *args], stdout=subprocess.PIPE,
                                    stderr=subprocess.DEVNULL, env=self.env, check=False)
            return result.stdout.rstrip(b'\n') if result.returncode == 0 else None
        except OSError:
            return None

    def read(self, path):
        try:
            f = (self.root / path).resolve()
            if not f.is_relative_to(self.root) or not f.is_file():
                return None
            return f.read_bytes()
        except (OSError, ValueError):
            return None

    def blob(self, commit, path):
        oid = self.git('rev-parse', '--verify', f'{commit}:{path}')
        if not oid:
            return None
        # cat-file output is binary; unlike other git output its final newline matters.
        try:
            p = subprocess.run(['/usr/bin/git', '-C', str(self.root), 'cat-file', 'blob', oid.decode('ascii')],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=self.env, check=False)
            return p.stdout if p.returncode == 0 else None
        except OSError:
            return None

    def history(self, path):
        if path not in self.history_cache:
            raw = self.git('log', '--full-history', '--format=%H', 'HEAD', '--', path) if self.git_repo else None
            self.history_cache[path] = raw.decode('ascii').splitlines() if raw else []
        return self.history_cache[path]

    def known(self, path):
        return self.read(path) is not None or path in self.former or bool(self.history(path))

    def resolve_with_revision(self, citation, as_of=None):
        path, a, b, orig_pin = parse(citation)
        pin = orig_pin
        present = path if self.read(path) is not None else self.former.get(path, path)
        now = self.read(present)
        if pin is None and as_of and self.git_repo:
            commit = self.git('rev-list', '-1', f'--before={as_of}T23:59:59Z', 'HEAD')
            old = self.blob(commit.decode('ascii'), path) if commit else None
            if old is not None:
                pin = digest(old)
        if pin is None:
            if now is None:
                return 'unresolved', 'path gone', None
            return (('unpinned', None, None) if b <= len(lines(now)) else ('unresolved', 'lines outside the file', None))
        old = self.read(path)
        if old is None or digest(old) != pin:
            old = now if now is not None and digest(now) == pin else None
        if old is None:
            area, rest = present.split('/', 1)
            old = self.read(f'{area}/raw/superseded/{rest[:-3]}@{pin}.md')
            if old is not None and digest(old) != pin:
                old = None
        if old is None and self.git_repo:
            for candidate in dict.fromkeys([path, present] + self.aliases.get(present, [])):
                for commit in self.history(candidate):
                    data = self.blob(commit, candidate)
                    if data is not None and digest(data) == pin:
                        old = data
                        break
                if old is not None:
                    break
        if old is None:
            return 'unresolved', ('no revision with that digest' if self.git_repo else 'history not available'), None
        old_lines = lines(old)
        if b > len(old_lines):
            return 'unresolved', 'lines outside the revision', None
        info = {'path': path, 'present': present, 'a': a, 'b': b, 'pin': orig_pin, 'old': old} if orig_pin is not None else None
        if now is None:
            return 'unresolved', 'path gone', info
        if digest(now) == pin:
            return 'exact', (f'{present}:{a}-{b}@{pin}' if present != path else None), info
        needle = [' '.join(s.split()) for s in old_lines[a-1:b]]
        haystack = [' '.join(s.split()) for s in lines(now)]
        if not any(needle):
            return 'changed', None, info
        hits = [i for i in range(len(haystack) - len(needle) + 1) if haystack[i:i+len(needle)] == needle]
        if len(hits) == 1:
            start = hits[0] + 1
            return 'moved', f'{present}:{start}-{start + len(needle) - 1}@{digest(now)}', info
        return (('changed', f'ambiguous {len(hits)}', info) if hits else ('changed', None, info))

    def resolve(self, citation, as_of=None):
        verdict, detail, _ = self.resolve_with_revision(citation, as_of)
        return verdict, detail

    def scan(self, text):
        pos = 0
        while pos < len(text):
            if pos and text[pos-1] in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-':
                pos += 1
                continue
            match = FORM.match(text, pos)
            if match:
                citation = match.group()
                try:
                    path, _, _, _ = parse(citation)
                    if self.known(path):
                        yield citation
                        pos = match.end()
                        continue
                except ValueError:
                    pass
            pos += 1


def date(value):
    try:
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
            raise ValueError()
        datetime.date.fromisoformat(value)
        return value
    except ValueError:
        raise argparse.ArgumentTypeError('expected YYYY-MM-DD')


DEFAULT_STORE = '/var/lib/ontology-platform/ont/corpus'
CLIENT = 'corpus-release'


class RecordRefusal(Exception):
    pass


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'))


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


def ont_call(args, payload, allow_unavailable=False):
    ont = os.environ.get('ONT') or 'ont'
    store = os.environ.get('CORPUS_STORE') or DEFAULT_STORE
    try:
        p = subprocess.run([ont, '--sql-store', store, *args],
                           input=json.dumps(payload, sort_keys=True, ensure_ascii=False),
                           capture_output=True, text=True, env=ont_env())
    except OSError as error:
        raise RecordRefusal(f'store_unavailable: {error}')
    resp = None
    if p.stdout and p.stdout.strip():
        try:
            resp = json.loads(p.stdout)
        except ValueError:
            resp = None
    if isinstance(resp, dict) and resp.get('status') == 'refused':
        if allow_unavailable and resp.get('code') == 'unavailable':
            return None
        code, detail = refusal_from_ont(resp)
        raise RecordRefusal(f'{code}: {detail}')
    if p.returncode != 0:
        detail = (p.stderr or p.stdout).strip() or f'exit {p.returncode}'
        raise RecordRefusal(f'store_error: {detail}')
    if not isinstance(resp, dict) or resp.get('status') != 'ok':
        raise RecordRefusal('store_error: unexpected store response')
    return resp


def is_already_applied(resp):
    res = resp.get('result') if isinstance(resp.get('result'), dict) else {}
    return bool(
        resp.get('already_applied')
        or resp.get('replayed')
        or resp.get('idempotent')
        or resp.get('outcome') == 'already_applied'
        or res.get('already_applied')
        or res.get('replayed')
        or res.get('idempotent')
        or res.get('outcome') == 'already_applied'
    )


def committed_info(file_name):
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0', GIT_OPTIONAL_LOCKS='0')
    path = Path(file_name).resolve()
    try:
        raw_bytes = path.read_bytes()
    except OSError as error:
        raise RecordRefusal(f'unreadable: {file_name}: {error}')
    def run_git(cwd, *args):
        p = subprocess.run(['/usr/bin/git', '-C', str(cwd), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=env, check=False)
        return p.stdout if p.returncode == 0 else None
    top_raw = run_git(path.parent, 'rev-parse', '--show-toplevel')
    if not top_raw:
        raise RecordRefusal(f'not_committed: {file_name}')
    top = Path(top_raw.rstrip(b'\n').decode('utf-8')).resolve()
    try:
        rel = path.relative_to(top).as_posix()
    except ValueError:
        raise RecordRefusal(f'not_committed: {file_name}')
    head_raw = run_git(top, 'rev-parse', '--verify', 'HEAD')
    if not head_raw:
        raise RecordRefusal(f'not_committed: {file_name}')
    commit = head_raw.rstrip(b'\n').decode('ascii')
    oid_raw = run_git(top, 'rev-parse', '--verify', f'HEAD:{rel}')
    if not oid_raw:
        raise RecordRefusal(f'not_committed: {file_name}')
    blob = run_git(top, 'cat-file', 'blob', oid_raw.rstrip(b'\n').decode('ascii'))
    if blob is None or blob != raw_bytes:
        raise RecordRefusal(f'not_committed: {file_name}')
    return rel, commit


def quote_digest(data, a, b):
    raw_parts = data.split(b'\n')
    if raw_parts and raw_parts[-1] == b'':
        raw_parts.pop()
    return hashlib.sha256(b''.join(part + b'\n' for part in raw_parts[a - 1:b])).hexdigest()


def citation_key(members):
    return hashlib.sha256(canonical_json(members).encode('utf-8')).hexdigest()[:32]


def stored_pinned(obj):
    """The pinned value of a stored citation object, None when the store does not show it."""
    for holder in (obj.get('head'), obj):
        fields = holder.get('fields') if isinstance(holder, dict) else None
        if isinstance(fields, dict) and 'pinned' in fields:
            value = fields['pinned']
            value = value.get('value') if isinstance(value, dict) else value
            return value if isinstance(value, str) else None
    props = obj.get('properties')
    if isinstance(props, dict) and isinstance(props.get('pinned'), str):
        return props['pinned']
    return None


def record_citations(corpus, entries):
    applied = already_applied = skipped = 0
    to_record = []
    for entry in entries:
        info = entry['info']
        if info is None:
            skipped += 1
        else:
            to_record.append(entry)
    if not to_record:
        return {'applied': 0, 'already_applied': 0, 'skipped': skipped}
    pub_resp = ont_call(['search'], {'object_type': 'publication', 'limit': 1})
    pub_res = pub_resp.get('result') if isinstance(pub_resp.get('result'), dict) else pub_resp
    pub_objs = pub_res.get('objects') if isinstance(pub_res.get('objects'), list) else []
    if not pub_objs:
        raise RecordRefusal('store_not_indexed: no publication in store')
    ns = pub_objs[0].get('id', {}).get('namespace')
    if not isinstance(ns, dict):
        raise RecordRefusal('store_error: publication id missing namespace')
    existing = {}
    cont = None
    while True:
        req = {'object_type': 'citation', 'limit': 1000}
        if cont is not None:
            req['continuation'] = cont
        cit_resp = ont_call(['search'], req, allow_unavailable=True)
        if cit_resp is None:
            break
        cit_res = cit_resp.get('result') if isinstance(cit_resp.get('result'), dict) else cit_resp
        for obj in cit_res.get('objects') or []:
            oid = obj.get('id')
            if isinstance(oid, dict) and isinstance(oid.get('native_key'), str):
                existing[oid['native_key']] = stored_pinned(obj)
        cont = cit_res.get('continuation')
        if not cont:
            break
    for entry in to_record:
        info = entry['info']
        qsha = quote_digest(info['old'], info['a'], info['b'])
        pub_item = corpus.item_for(info['path'], info['present'])
        pinned = f"{info['path']}:{info['a']}-{info['b']}@{info['pin']}"
        members = {
            'citing_file': entry['citing_file'],
            'citing_commit': entry['citing_commit'],
            'quote_sha256': qsha,
            'publication': pub_item,
            'verdict': entry['verdict'],
            'line': entry['line'],
        }
        # The key before the pinned range was a member: a citation stored under it
        # with this pinned range is the same citation and is not recorded again.
        legacy = citation_key(members)
        key = citation_key(dict(members, pinned=pinned))
        if key in existing or (legacy in existing and existing[legacy] == pinned):
            already_applied += 1
            continue
        params = {
            'citation': {'object_type': 'citation', 'namespace': ns, 'native_key': key},
            'pinned': pinned,
            'quote_sha256': qsha,
            'citing_file': entry['citing_file'],
            'citing_commit': entry['citing_commit'],
            'last_verdict': entry['verdict'],
        }
        if pub_item is not None:
            params['publication'] = {'object_type': 'publication', 'namespace': ns, 'native_key': pub_item}
        req_id = 'record_citation-' + hashlib.sha256(canonical_json(params).encode('utf-8')).hexdigest()[:16]
        resp = ont_call(['action', 'apply', '--client', CLIENT], {
            'action_type': 'record_citation',
            'parameters': params,
            'request_id': req_id,
            'role': 'corpus_intake',
        })
        if is_already_applied(resp):
            already_applied += 1
        else:
            applied += 1
        existing[key] = pinned
    return {'applied': applied, 'already_applied': already_applied, 'skipped': skipped}


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--corpus', default=str(Path(__file__).resolve().parent.parent))
    commands = parser.add_subparsers(dest='command', required=True)
    pin = commands.add_parser('pin')
    pin.add_argument('citations', nargs='+')
    resolve = commands.add_parser('resolve')
    resolve.add_argument('--as-of', type=date)
    resolve.add_argument('citations', nargs='+')
    check = commands.add_parser('check')
    check.add_argument('--as-of', type=date)
    check.add_argument('--json', action='store_true')
    check.add_argument('--record', action='store_true')
    check.add_argument('files', nargs='+')
    args = parser.parse_args(argv)
    corpus = Corpus(args.corpus)
    if args.command in ('pin', 'resolve'):
        for citation in args.citations:
            try:
                path, a, b, old_pin = parse(citation)
                if args.command == 'pin':
                    data = corpus.read(path)
                    if data is None:
                        raise ValueError('no such file')
                    if b > len(lines(data)):
                        raise ValueError('lines outside the file')
            except ValueError as error:
                print(f'cite: {citation}: {error}', file=sys.stderr)
                return 2
        if args.command == 'pin':
            for citation in args.citations:
                path, a, b, _ = parse(citation)
                print(f'{path}:{a}-{b}@{digest(corpus.read(path))}')
            return 0
        rows = [(c, *corpus.resolve(c, args.as_of)) for c in args.citations]
        for citation, verdict, detail in rows:
            print(f'{citation} {verdict}' + (f' {detail}' if detail else ''))
        return int(any(v not in ('exact', 'unpinned') for _, v, _ in rows))
    file_contents = []
    committed = {}
    for name in args.files:
        try:
            content = Path(name).read_text(encoding='utf-8')
        except (OSError, UnicodeError) as error:
            print(f'cite: {name}: {error}', file=sys.stderr)
            return 2
        if args.record:
            try:
                committed[name] = committed_info(name)
            except RecordRefusal as error:
                print(f'cite: {error}', file=sys.stderr)
                return 2
        file_contents.append((name, content))
    rows = []
    record_entries = []
    for name, content in file_contents:
        for number, line in enumerate(content.splitlines(), 1):
            for citation in corpus.scan(line):
                verdict, detail, info = corpus.resolve_with_revision(citation, args.as_of)
                rows.append(dict(file=name, line=number, citation=citation, verdict=verdict, detail=detail))
                if args.record:
                    citing_file, citing_commit = committed[name]
                    record_entries.append(dict(
                        citing_file=citing_file,
                        citing_commit=citing_commit,
                        line=number,
                        verdict=verdict,
                        info=info,
                    ))
    recorded = None
    if args.record:
        try:
            recorded = record_citations(corpus, record_entries)
        except RecordRefusal as error:
            print(f'cite: {error}', file=sys.stderr)
            return 2
    counts = {key: sum(row['verdict'] == key for row in rows) for key in ('exact', 'moved', 'changed', 'unresolved', 'unpinned')}
    result = dict(files=len(args.files), citations=len(rows), **counts, rows=rows)
    if recorded is not None:
        result['recorded'] = recorded
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for row in rows:
            print(f"{row['file']}:{row['line']}: {row['citation']} {row['verdict']}" + (f" {row['detail']}" if row['detail'] else ''))
        summary = f"citations: {len(args.files)} files, {len(rows)} citations, " + ', '.join(f'{counts[k]} {k}' for k in counts)
        if recorded is not None:
            summary += f"; recorded: {recorded['applied']} applied, {recorded['already_applied']} already_applied, {recorded['skipped']} skipped"
        print(summary)
    return int(any(counts[k] for k in ('moved', 'changed', 'unresolved')))


if __name__ == '__main__':
    sys.exit(main())
