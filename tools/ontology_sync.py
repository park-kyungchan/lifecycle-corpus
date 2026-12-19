"""Ontology publication reconciliation, live ruling sync, and offline ruling snapshot TTL (stdlib only).

Subcommands:
  reconcile-publications --corpus-root DIR [--container NAME] [--db NAME] [--json]
      Compare working-copy published manifests (palantir/, anthropic/) against corpus.object_publication.
  sync-rulings [--container NAME] [--db NAME] [--dry-run]
      Atomically sync active corpus.object_publication_ruling + removed/duplicate publications into
      public.corpus_live_rulings (withdrawn/removed/same_as_redirect hard-excluded; superseded 0.55x).
  export-snapshot --out FILE [--container NAME] [--db NAME] [--ttl-hours N]
      Write a timestamped offline ruling snapshot JSON with SHA-256 digest and TTL.
  check-snapshot FILE [--expired-ok]
      Verify offline ruling snapshot digest and TTL (exit 2 on expiry/tamper unless --expired-ok).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

PSQL_OPTS = ('-v', 'ON_ERROR_STOP=1', '-AtqX', '-F', '\t')
NON_PUBLICATION_KINDS = frozenset({'raw', 'index', 'map'})
VALID_RULING_STATES = frozenset({'withdrawn', 'removed', 'same_as_redirect', 'superseded'})


def _utc_now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def _iso(ts):
    return ts.strftime('%Y-%m-%dT%H:%M:%SZ')


def _sql_str(value):
    if '\x00' in value:
        raise ValueError('null byte in SQL string')
    return "'" + value.replace("'", "''") + "'"


def _transport_cmd(container, db):
    psql = os.environ.get('CORPUS_PSQL', '').strip()
    if psql:
        return [psql, '-U', 'postgres', '-d', db or 'corpus', *PSQL_OPTS]
    if container:
        return ['docker', 'exec', '-u', 'postgres', '-i', container, 'psql', '-U', 'postgres', '-d', db or 'corpus', *PSQL_OPTS]
    raise RuntimeError('no_transport: set CORPUS_PSQL or pass --container')


SYNC_SOURCE = 'ontology_sync'
MAX_TTL_HOURS = 24
MAX_CLOCK_SKEW_HOURS = 0.25


def _run_psql(cmd, sql):
    try:
        proc = subprocess.run(cmd, input=sql, capture_output=True, text=True, encoding='utf-8', timeout=60)
    except (subprocess.SubprocessError, OSError) as exc:
        raise RuntimeError(f'psql_failed: {exc.__class__.__name__}') from None
    if proc.returncode != 0:
        err = ' '.join(proc.stderr.strip().splitlines()) or f'exit {proc.returncode}'
        raise RuntimeError(f'psql_failed: {err}')
    return proc.stdout


def load_published_manifest(corpus_root):
    """Return {path: record} for published items in palantir/ and anthropic/ manifests (excludes raw/index)."""
    root = Path(corpus_root)
    items = {}
    for area in ('palantir', 'anthropic'):
        mp = root / area / 'index' / 'manifest.jsonl'
        if not mp.is_file():
            continue
        for line in mp.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            path = rec.get('path') or ''
            if not path or '/raw/' in path or '/index/' in path:
                continue
            kind = (rec.get('kind') or rec.get('class') or '').lower()
            if kind in NON_PUBLICATION_KINDS:
                continue
            # Skip top-level rendered hub files (README/INDEX/START/TRENDS/SOURCES)
            parts = path.split('/')
            if len(parts) == 2 and parts[1].endswith('.md'):
                continue
            items[path] = rec
    return items


def reconcile_diff(manifest_items, ontology_rows):
    """Compute pure parity diff between manifest_items ({path: rec}) and ontology_rows ({path: (sha, ps, dup)})."""
    m_paths = set(manifest_items)
    o_paths = set(ontology_rows)
    missing = sorted(m_paths - o_paths)
    extra = sorted(o_paths - m_paths)
    drifted = []
    unknown_sha = []
    for p in sorted(m_paths & o_paths):
        m_sha = manifest_items[p].get('sha256') or ''
        o_sha = ontology_rows[p][0] or ''
        if not m_sha or not o_sha:
            unknown_sha.append(p)
        elif m_sha != o_sha:
            drifted.append(p)
    matched = len(m_paths & o_paths) - len(drifted) - len(unknown_sha)
    parity = round(100.0 * matched / len(m_paths), 2) if m_paths else 100.0
    return {
        'manifest_published': len(m_paths),
        'ontology_publications': len(o_paths),
        'missing_publications': len(missing),
        'missing_paths': missing,
        'extra_publications': len(extra),
        'drifted_sha256': len(drifted),
        'drifted_paths': drifted,
        'unknown_sha256': len(unknown_sha),
        'parity_pct': parity,
        'ok': len(missing) == 0 and len(drifted) == 0 and len(unknown_sha) == 0,
    }


def fetch_ontology_publications(cmd):
    raw = _run_psql(
        cmd,
        "SELECT path, COALESCE(sha256, ''), COALESCE(publisher_state, ''), "
        "CASE WHEN jsonb_typeof(duplicate_of) = 'object' AND duplicate_of ? 'native_key' THEN '1' ELSE '0' END "
        "FROM corpus.object_publication WHERE path IS NOT NULL;\n",
    )
    out = {}
    for line in raw.splitlines():
        if not line:
            continue
        cols = line.split('\t')
        if len(cols) >= 4:
            out[cols[0]] = (cols[1], cols[2], cols[3] == '1')
    return out


def fetch_live_rulings(cmd):
    """Read active rulings atomically via json_agg in one REPEATABLE READ snapshot.

    Maps open/active publication_ruling -> 'withdrawn' (fail-closed if any fails to resolve to a path),
    publisher_state='removed' -> 'removed', and valid duplicate_of object -> 'same_as_redirect' with
    resolved canonical_path (fail-closed if canonical publication is missing).
    """
    sql = (
        "BEGIN READ ONLY ISOLATION LEVEL REPEATABLE READ;\n"
        "SELECT json_build_object("
        "  'unresolved_rulings', ("
        "    SELECT count(*) FROM corpus.object_publication_ruling r"
        "     LEFT JOIN corpus.object_publication p ON p._key = (r.publication->>'native_key')"
        "     WHERE COALESCE(r.status, 'open') IN ('open', 'active') AND (p.path IS NULL)"
        "  ),"
        "  'unresolved_dups', ("
        "    SELECT count(*) FROM corpus.object_publication p"
        "     LEFT JOIN corpus.object_publication c ON c._key = (p.duplicate_of->>'native_key')"
        "     WHERE jsonb_typeof(p.duplicate_of) = 'object' AND p.duplicate_of ? 'native_key'"
        "       AND p.path IS NOT NULL AND c.path IS NULL"
        "  ),"
        "  'rows', COALESCE(("
        "    SELECT json_agg(row_to_json(u)) FROM ("
        "      SELECT p.path AS path, 'withdrawn'::text AS ruling_state, NULL::text AS canonical_path"
        "        FROM corpus.object_publication_ruling r"
        "        JOIN corpus.object_publication p ON p._key = (r.publication->>'native_key')"
        "       WHERE COALESCE(r.status, 'open') IN ('open', 'active') AND p.path IS NOT NULL"
        "      UNION ALL"
        "      SELECT path, 'removed'::text, NULL::text"
        "        FROM corpus.object_publication"
        "       WHERE publisher_state = 'removed' AND path IS NOT NULL"
        "      UNION ALL"
        "      SELECT p.path, 'same_as_redirect'::text, c.path"
        "        FROM corpus.object_publication p"
        "        JOIN corpus.object_publication c ON c._key = (p.duplicate_of->>'native_key')"
        "       WHERE jsonb_typeof(p.duplicate_of) = 'object' AND p.duplicate_of ? 'native_key'"
        "         AND p.path IS NOT NULL AND c.path IS NOT NULL"
        "    ) u"
        "  ), '[]'::json)"
        ")::text;\n"
        "COMMIT;\n"
    )
    raw = _run_psql(cmd, sql).strip()
    if not raw:
        raise RuntimeError('empty_rulings_response')
    data = json.loads(raw.splitlines()[-1])
    if int(data.get('unresolved_rulings', 0)) > 0:
        raise RuntimeError(f"unresolved_rulings: {data['unresolved_rulings']} active rulings failed to resolve")
    if int(data.get('unresolved_dups', 0)) > 0:
        raise RuntimeError(f"unresolved_duplicates: {data['unresolved_dups']} duplicate_of refs failed to resolve")

    # Precedence: withdrawn > removed > same_as_redirect > superseded
    prec = {'withdrawn': 4, 'removed': 3, 'same_as_redirect': 2, 'superseded': 1}
    merged = {}
    for row in data.get('rows') or []:
        path = row.get('path')
        state = row.get('ruling_state')
        canon = row.get('canonical_path') or None
        if not path or state not in VALID_RULING_STATES:
            continue
        if path not in merged or prec[state] > prec[merged[path]['ruling_state']]:
            merged[path] = {'path': path, 'ruling_state': state, 'canonical_path': canon, 'source': SYNC_SOURCE}
    return [merged[k] for k in sorted(merged)]


def build_sync_rulings_sql(rulings, allow_empty=False):
    """Emit serialized atomic replacement SQL scoped strictly to source='ontology_sync' (preserves superseded)."""
    lines = [
        'BEGIN;',
        "SELECT pg_advisory_xact_lock(hashtext('corpus_ruling_sync'));",
    ]
    if not rulings and not allow_empty:
        lines.append(
            "DO $$ BEGIN "
            "IF EXISTS (SELECT 1 FROM public.corpus_live_rulings WHERE source = 'ontology_sync') THEN "
            "RAISE EXCEPTION 'refusing empty ruling sync without --allow-empty'; "
            "END IF; END $$;"
        )
    lines.append("DELETE FROM public.corpus_live_rulings WHERE source = 'ontology_sync';")
    if rulings:
        vals = []
        for r in rulings:
            canon = 'NULL' if not r.get('canonical_path') else _sql_str(r['canonical_path'])
            vals.append(f"({_sql_str(r['path'])}, {_sql_str(r['ruling_state'])}, {canon}, now(), {_sql_str(SYNC_SOURCE)})")
        lines.append(
            'INSERT INTO public.corpus_live_rulings (path, ruling_state, canonical_path, effective_at, source) VALUES '
            + ', '.join(vals) + ' ON CONFLICT (path) DO UPDATE SET '
            'ruling_state = EXCLUDED.ruling_state, canonical_path = EXCLUDED.canonical_path, source = EXCLUDED.source;'
        )
    lines.append('COMMIT;')
    return '\n'.join(lines) + '\n'


def compute_snapshot_sha256(snapshot):
    payload = {k: v for k, v in snapshot.items() if k != 'sha256'}
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()


def write_snapshot(out_path, rulings, ttl_hours=24, now_ts=None):
    now_ts = now_ts or _utc_now()
    ordered = sorted(rulings, key=lambda r: r['path'])
    snap = {
        'ruling_snapshot_at': _iso(now_ts),
        'ruling_ttl_hours': int(ttl_hours),
        'count': len(ordered),
        'rulings': ordered,
    }
    snap['sha256'] = compute_snapshot_sha256(snap)
    out_p = Path(out_path)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='.ruling_snap-', dir=out_p.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(snap, f, sort_keys=True, indent=2)
            f.write('\n')
            f.flush()
            os.fchmod(f.fileno(), 0o644)
            os.fsync(f.fileno())
        os.replace(tmp, out_p)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    return snap


def verify_snapshot(snap_path, expired_ok=False, now_ts=None):
    """Verify snapshot integrity (unkeyed SHA-256, not authenticity) and enforce capped 24h TTL."""
    now_ts = now_ts or _utc_now()
    snap = json.loads(Path(snap_path).read_text(encoding='utf-8'))
    if not isinstance(snap, dict) or 'ruling_snapshot_at' not in snap or 'rulings' not in snap:
        return False, {'ok': False, 'reason': 'snapshot_malformed'}
    if snap.get('sha256') != compute_snapshot_sha256(snap):
        return False, {'ok': False, 'reason': 'snapshot_sha256_mismatch'}
    taken = dt.datetime.strptime(snap['ruling_snapshot_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)
    ttl_h = min(int(snap.get('ruling_ttl_hours', MAX_TTL_HOURS)), MAX_TTL_HOURS)
    if ttl_h < 1:
        return False, {'ok': False, 'reason': 'snapshot_invalid_ttl'}
    age_h = (now_ts - taken).total_seconds() / 3600.0
    if age_h < -MAX_CLOCK_SKEW_HOURS:
        return False, {'ok': False, 'reason': 'snapshot_future_timestamp', 'age_hours': round(age_h, 2)}
    expired = age_h > ttl_h
    if expired and not expired_ok:
        return False, {'ok': False, 'reason': 'snapshot_expired', 'age_hours': round(age_h, 2), 'ttl_hours': ttl_h}
    return True, {'ok': True, 'expired': expired, 'age_hours': round(age_h, 2), 'ttl_hours': ttl_h, 'count': snap.get('count', 0)}


def main(argv=None):
    p = argparse.ArgumentParser(description='Corpus Ontology publication reconcile and live ruling sync.')
    sub = p.add_subparsers(dest='cmd', required=True)

    sp_rec = sub.add_parser('reconcile-publications')
    sp_rec.add_argument('--corpus-root', required=True)
    sp_rec.add_argument('--container', default='ap-pg')
    sp_rec.add_argument('--db', default='corpus')

    sp_sync = sub.add_parser('sync-rulings')
    sp_sync.add_argument('--container', default='ap-pg')
    sp_sync.add_argument('--db', default='corpus')
    sp_sync.add_argument('--dry-run', action='store_true')
    sp_sync.add_argument('--allow-empty', action='store_true')

    sp_exp = sub.add_parser('export-snapshot')
    sp_exp.add_argument('--out', required=True)
    sp_exp.add_argument('--container', default='ap-pg')
    sp_exp.add_argument('--db', default='corpus')
    sp_exp.add_argument('--ttl-hours', type=int, default=24)

    sp_chk = sub.add_parser('check-snapshot')
    sp_chk.add_argument('path')
    sp_chk.add_argument('--expired-ok', action='store_true')

    args = p.parse_args(argv)
    try:
        if args.cmd == 'reconcile-publications':
            cmd = _transport_cmd(args.container, args.db)
            rep = reconcile_diff(load_published_manifest(args.corpus_root), fetch_ontology_publications(cmd))
            print(json.dumps(rep, sort_keys=True, indent=2))
            return 0 if rep['ok'] else 1
        if args.cmd == 'sync-rulings':
            cmd = _transport_cmd(args.container, args.db)
            rulings = fetch_live_rulings(cmd)
            sql = build_sync_rulings_sql(rulings, allow_empty=args.allow_empty)
            if args.dry_run:
                sys.stdout.write(sql)
            else:
                _run_psql(cmd, sql)
                print(json.dumps({'ok': True, 'synced': len(rulings)}, sort_keys=True))
            return 0
        if args.cmd == 'export-snapshot':
            cmd = _transport_cmd(args.container, args.db)
            snap = write_snapshot(args.out, fetch_live_rulings(cmd), ttl_hours=args.ttl_hours)
            print(json.dumps({'ok': True, 'out': args.out, 'count': snap['count'], 'sha256': snap['sha256']}, sort_keys=True))
            return 0
        if args.cmd == 'check-snapshot':
            ok, rep = verify_snapshot(args.path, expired_ok=args.expired_ok)
            print(json.dumps(rep, sort_keys=True))
            return 0 if ok else 2
    except (RuntimeError, ValueError, OSError, KeyError, AttributeError, json.JSONDecodeError) as exc:
        sys.stderr.write(f'ontology_sync: {exc}\n')
        return 2
    return 2


if __name__ == '__main__':
    sys.exit(main())
