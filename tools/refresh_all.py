"""Refresh the roots of this corpus from their publishers: one entry point for every source
(specs/refresh.md, designs/refresh.md).

  python3 -I -B tools/refresh_all.py --cache <dir> [--source <name> ...] [--step <step>]
                                     [--dry-run | --apply] [--limit N] [--recheck | --no-recheck]
                                     [--url <url> ...] [--date YYYY-MM-DD] [--offline] [--show N]
                                     [--dl <dir> ...] [--de16 <file>]

Sources (all of them by default): palantir-docs, palantir-blog, palantir-talks, anthropic, youtube.
Steps, in order: discover, diff, fetch, convert, apply; --step runs one of them alone, from what the
earlier steps left in the cache. Without --step:

  --dry-run   discover (index documents only: sitemaps, feeds, navigation, playlists) and diff, then
              report what fetch, convert and apply would do; nothing written in the repository and no
              page fetched.
  (neither)   discover, diff, fetch, convert, diff again: the delta with changed and unchanged copies;
              the repository untouched.
  --apply     the same, then apply: new copies added and changed ones replaced through
              tools/refresh.py (with the kind of each change), what the run observed of the copies
              written on their records (a URL that is another URL of a copy as one of its aliases, a
              copy's publisher_state; specs/refresh.md R20 to R23), then the renders
              (ci/check_palantir.py --render, ci/check_anthropic.py --render) for roots written;
              ./check is not run here.

The cache directory (outside the repository) holds everything fetched and made, under
<cache>/<source>/ and <cache>/http/; a file already there is not fetched again, so a run can be resumed
and repeated; start a new cache for a new refresh. --limit N fetches at most N pages a source. The
summary ends the output: per source the counts of new, changed, removed and the other states, the files
written, and a note that ./check was not run.

palantir-talks and youtube only report: talks are transcribed by hand (captions by yt-dlp, else
speech recognition), and YouTube captions are fetched by yt-dlp on another machine into a dl
directory (--dl) that tools/youtube_build.py turns into the root youtube/.

Python 3, standard library only; curl fetches the pages (see tools/refresh/common.py).
"""
import argparse
import importlib.util
import json
import pathlib
import subprocess
import sys
import time

REPO = pathlib.Path(__file__).resolve().parent.parent
HERE = REPO / "tools" / "refresh"
SOURCES = {"palantir-docs": "palantir_docs", "palantir-blog": "palantir_blog", "palantir-talks": "palantir_talks",
           "anthropic": "anthropic", "youtube": "youtube"}
STEP_ORDER = ("discover", "diff", "fetch", "convert", "apply")


def load_common():
    name = "corpus_refresh_common"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, HERE / "common.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def make_ctx(common, name, args, http, repo=REPO, out=None):
    source = common.load(SOURCES[name])
    ctx = common.Ctx(source, repo, args.cache, http=http, date=args.date, dry_run=args.dry_run,
                     limit=args.limit, recheck=args.recheck, recheck_all=(args.recheck is True),
                     urls=args.url, show=args.show, out=out,
                     options={"dl": args.dl or [], "de16": args.de16})
    ctx.dir.mkdir(parents=True, exist_ok=True)
    ctx.written = []
    ctx.seconds = 0.0
    return ctx


def run_steps(common, ctx, steps, args):
    started = time.monotonic()
    for step in steps:
        if step == "apply" and not (args.apply or args.dry_run):
            ctx.say(f"{ctx.source.NAME} apply: refused without --apply")
            continue
        own = getattr(ctx.source, step, None) if step in getattr(ctx.source, "OWN_STEPS", ()) else None
        result = (own or common.STEPS[step])(ctx)
        if step == "apply" and result:
            ctx.written += result
    ctx.seconds += time.monotonic() - started
    return ctx


def run_source(common, name, args, http, repo=REPO, out=None):
    """Run the steps of one source; the context (its lines and counts)."""
    ctx = make_ctx(common, name, args, http, repo=repo, out=out)
    if args.step:
        steps = [args.step]
    elif args.dry_run:
        steps = ["discover", "diff", "fetch", "convert", "apply"]
    else:
        steps = ["discover", "diff", "fetch", "convert", "diff"] + (["apply"] if args.apply else [])
    return run_steps(common, ctx, steps, args)


def counts(common, ctx):
    plan = common.read_jsonl(ctx.dir / "plan.jsonl")
    c = {}
    for e in plan:
        c[e["state"]] = c.get(e["state"], 0) + 1
    return c


def not_compared_of(ctx, use_stats=True):
    if use_stats:
        stats = ctx.dir / "stats.json"
        if stats.is_file():
            import json
            try:
                data = json.loads(stats.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return int(data.get("not_compared", 0))
            except (OSError, ValueError, TypeError, AttributeError):
                pass
    return getattr(ctx, "not_compared", 0)


def load_pending_renders(cache):
    p = pathlib.Path(cache) / "render_pending.json"
    if not p.is_file():
        return set()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return {r for r in data if isinstance(r, str)} if isinstance(data, list) else set()
    except (OSError, ValueError):
        return set()


def save_pending_renders(cache, roots):
    p = pathlib.Path(cache) / "render_pending.json"
    if roots:
        p.write_text(json.dumps(sorted(roots)) + "\n", encoding="utf-8")
    else:
        p.unlink(missing_ok=True)


def finish(repo, written_roots, out):
    """Run --render only for roots that actually had files written; never run ./check directly here.
    Returns (ok, status line)."""
    ok = True
    for root, program in (("palantir", "ci/check_palantir.py"), ("anthropic", "ci/check_anthropic.py")):
        if root in written_roots:
            done = subprocess.run([sys.executable, "-I", "-B", program, "--render"], cwd=repo,
                                  capture_output=True, text=True)
            lines = (done.stdout + "\n" + done.stderr).strip().splitlines()
            out(f"render {root}: exit {done.returncode}: {lines[-1] if lines else ''}")
            if done.returncode != 0:
                ok = False
    return ok, "not run (run ap check or GitHub rust)"


def main(argv=None, repo=REPO, http=None):
    ap = argparse.ArgumentParser(prog="refresh_all.py", description=__doc__.split("\n")[0])
    ap.add_argument("--cache", required=True)
    ap.add_argument("--source", action="append", choices=sorted(SOURCES))
    ap.add_argument("--step", choices=STEP_ORDER)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    ap.add_argument("--limit", type=int)
    rc = ap.add_mutually_exclusive_group()
    rc.add_argument("--recheck", dest="recheck", action="store_const", const=True)
    rc.add_argument("--no-recheck", dest="recheck", action="store_const", const=False)
    ap.add_argument("--url", action="append")
    ap.add_argument("--date")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--show", type=int, default=10)
    ap.add_argument("--dl", action="append")
    ap.add_argument("--de16")
    args = ap.parse_args(argv)
    cache = pathlib.Path(args.cache).resolve()
    if cache == repo or repo in cache.parents:
        ap.error("--cache must be outside the repository")
    args.cache = cache
    if args.step == "apply" and not (args.apply or args.dry_run):
        ap.error("--step apply needs --apply (or --dry-run)")
    if args.url and not args.source:
        ap.error("--url requires --source")
    if args.url and len(args.source) != 1:
        ap.error("--url requires exactly one --source")
    if args.url and args.step:
        ap.error("--url cannot be combined with --step")
    if args.url and args.recheck is False:
        ap.error("--url cannot be combined with --no-recheck")
    bad = [s for s in (args.source or []) if s not in ("palantir-docs", "palantir-blog", "anthropic")]
    if args.url and bad:
        ap.error(f"--url is not supported for: {', '.join(bad)}")
    common = load_common()
    http = http or common.Http(cache / "http", offline=args.offline, log=print)
    names = list(dict.fromkeys(args.source or list(SOURCES)))
    ctxs = [make_ctx(common, n, args, http, repo=repo) for n in names]
    if args.step:
        for ctx in ctxs:
            run_steps(common, ctx, [args.step], args)
    elif args.dry_run:
        # Discover all sources first so a listing failure stops before reporting partial state.
        for ctx in ctxs:
            run_steps(common, ctx, ["discover", "diff"], args)
        for ctx in ctxs:
            run_steps(common, ctx, ["fetch", "convert", "apply"], args)
    else:
        # Discover all sources before fetching or applying any source (fail closed, no partial apply).
        for ctx in ctxs:
            run_steps(common, ctx, ["discover", "diff"], args)
        for ctx in ctxs:
            run_steps(common, ctx, ["fetch", "convert", "diff"], args)
        if args.apply:
            for ctx in ctxs:
                run_steps(common, ctx, ["apply"], args)
    print("summary:")
    written_roots = set()
    any_failed = False
    for ctx in ctxs:
        c = counts(common, ctx)
        main_counts = ", ".join(f"{k} {c.get(k, 0)}" for k in ("new", "changed", "removed"))
        rest = ", ".join(f"{k} {v}" for k, v in sorted(c.items()) if k not in ("new", "changed", "removed"))
        nc = not_compared_of(ctx, use_stats=(not args.step or args.step == "diff"))
        nc_part = f"; not compared: {nc}" if nc else ""
        if ctx.written:
            written_roots.add(getattr(ctx.source, "ROOT", None))
        if (
            getattr(ctx, "failed", False)
            or getattr(ctx, "convert_errors", ())
            or any(e.get("state") == "failed" and e.get("retryable") for e in common.read_jsonl(ctx.dir / "plan.jsonl"))
        ):
            any_failed = True
        print(f"  {ctx.source.NAME}: {main_counts}{'; ' + rest if rest else ''}{nc_part}; "
              f"{len(set(ctx.written))} files written; {ctx.seconds:.0f} s")
    print(f"  requests: {http.requests}")
    if args.apply and not args.step or args.step == "apply" and args.apply:
        pending = load_pending_renders(cache)
        requested_roots = {getattr(ctx.source, "ROOT", None) for ctx in ctxs if getattr(ctx.source, "ROOT", None)}
        to_render = {r for r in written_roots if r} | (pending & requested_roots)
        if to_render:
            failed_roots = set()
            line = "not run (run ap check or GitHub rust)"
            for root in ("palantir", "anthropic"):
                if root in to_render:
                    ok, line = finish(repo, {root}, print)
                    if not ok:
                        failed_roots.add(root)
            save_pending_renders(cache, (pending - to_render) | failed_roots)
            if failed_roots:
                any_failed = True
            print(f"  check: {line}")
        else:
            print("  check: not run (nothing applied)")
    else:
        print("  check: not run (nothing applied)")
    return 1 if any_failed else 0


if __name__ == "__main__":
    sys.exit(main())
