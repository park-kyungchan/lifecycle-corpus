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

    def resolve(self, citation, as_of=None):
        path, a, b, pin = parse(citation)
        present = path if self.read(path) is not None else self.former.get(path, path)
        now = self.read(present)
        if pin is None and as_of and self.git_repo:
            commit = self.git('rev-list', '-1', f'--before={as_of}T23:59:59Z', 'HEAD')
            old = self.blob(commit.decode('ascii'), path) if commit else None
            if old is not None:
                pin = digest(old)
        if pin is None:
            if now is None:
                return 'unresolved', 'path gone'
            return ('unpinned', None) if b <= len(lines(now)) else ('unresolved', 'lines outside the file')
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
            return 'unresolved', 'no revision with that digest' if self.git_repo else 'history not available'
        old_lines = lines(old)
        if b > len(old_lines):
            return 'unresolved', 'lines outside the revision'
        if now is None:
            return 'unresolved', 'path gone'
        if digest(now) == pin:
            return 'exact', f'{present}:{a}-{b}@{pin}' if present != path else None
        needle = [' '.join(s.split()) for s in old_lines[a-1:b]]
        haystack = [' '.join(s.split()) for s in lines(now)]
        if not any(needle):
            return 'changed', None
        hits = [i for i in range(len(haystack) - len(needle) + 1) if haystack[i:i+len(needle)] == needle]
        if len(hits) == 1:
            start = hits[0] + 1
            return 'moved', f'{present}:{start}-{start + len(needle) - 1}@{digest(now)}'
        return ('changed', f'ambiguous {len(hits)}') if hits else ('changed', None)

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
    rows = []
    for name in args.files:
        try:
            content = Path(name).read_text(encoding='utf-8')
        except (OSError, UnicodeError) as error:
            print(f'cite: {name}: {error}', file=sys.stderr)
            return 2
        for number, line in enumerate(content.splitlines(), 1):
            for citation in corpus.scan(line):
                verdict, detail = corpus.resolve(citation, args.as_of)
                rows.append(dict(file=name, line=number, citation=citation, verdict=verdict, detail=detail))
    counts = {key: sum(row['verdict'] == key for row in rows) for key in ('exact', 'moved', 'changed', 'unresolved', 'unpinned')}
    result = dict(files=len(args.files), citations=len(rows), **counts, rows=rows)
    if args.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for row in rows:
            print(f"{row['file']}:{row['line']}: {row['citation']} {row['verdict']}" + (f" {row['detail']}" if row['detail'] else ''))
        print(f"citations: {len(args.files)} files, {len(rows)} citations, " + ', '.join(f'{counts[k]} {k}' for k in counts))
    return int(any(counts[k] for k in ('moved', 'changed', 'unresolved')))


if __name__ == '__main__':
    sys.exit(main())
