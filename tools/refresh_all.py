"""Refresh the roots of this corpus from their publishers: one entry point for every source
(specs/refresh.md, designs/refresh.md).

  python3 -I -B tools/refresh_all.py --cache <dir> [--source <name> ...] [--step <step>]
                                     [--dry-run | --apply] [--limit N] [--recheck | --no-recheck]
                                     [--date YYYY-MM-DD] [--offline] [--show N]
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
              (ci/check_palantir.py --render, ci/check_anthropic.py --render) and ./check.

The cache directory (outside the repository) holds everything fetched and made, under
<cache>/<source>/ and <cache>/http/; a file already there is not fetched again, so a run can be resumed
and repeated; start a new cache for a new refresh. --limit N fetches at most N pages a source. The
summary ends the output: per source the counts of new, changed, removed and the other states, the files
written, and the last line of ./check.

palantir-talks and youtube only report: talks are transcribed by hand (captions by yt-dlp, else
speech recognition), and YouTube captions are fetched by yt-dlp on another machine into a dl
directory (--dl) that tools/youtube_build.py turns into the root youtube/.

Python 3, standard library only; curl fetches the pages (see tools/refresh/common.py).
"""
import argparse
import importlib.util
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


def run_source(common, name, args, http, repo=REPO, out=None):
    """Run the steps of one source; the context (its lines and counts)."""
    source = common.load(SOURCES[name])
    ctx = common.Ctx(source, repo, args.cache, http=http, date=args.date, dry_run=args.dry_run,
                     limit=args.limit, recheck=args.recheck, show=args.show, out=out,
                     options={"dl": args.dl or [], "de16": args.de16})
    ctx.dir.mkdir(parents=True, exist_ok=True)
    if args.step:
        steps = [args.step]
    elif args.dry_run:
        steps = ["discover", "diff", "fetch", "convert", "apply"]
    else:
        steps = ["discover", "diff", "fetch", "convert", "diff"] + (["apply"] if args.apply else [])
    ctx.written = []
    started = time.monotonic()
    for step in steps:
        if step == "apply" and not (args.apply or args.dry_run):
            ctx.say(f"{name} apply: refused without --apply")
            continue
        own = getattr(source, step, None) if step in getattr(source, "OWN_STEPS", ()) else None
        result = (own or common.STEPS[step])(ctx)
        if step == "apply" and result:
            ctx.written += result
    ctx.seconds = time.monotonic() - started
    return ctx


def counts(common, ctx):
    plan = common.read_jsonl(ctx.dir / "plan.jsonl")
    c = {}
    for e in plan:
        c[e["state"]] = c.get(e["state"], 0) + 1
    return c


def finish(repo, sources, out):
    """The renders of the roots touched and ./check; the last line of ./check."""
    for root, program in (("palantir", "ci/check_palantir.py"), ("anthropic", "ci/check_anthropic.py")):
        if any(s.startswith(root) for s in sources):
            done = subprocess.run([sys.executable, "-I", "-B", program, "--render"], cwd=repo,
                                  capture_output=True, text=True)
            out(f"render {root}: exit {done.returncode}: {(done.stdout.strip().splitlines() or [''])[-1]}")
    done = subprocess.run(["./check"], cwd=repo, capture_output=True, text=True)
    lines = (done.stdout + done.stderr).strip().splitlines()
    return lines[-1] if lines else f"exit {done.returncode}"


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
    common = load_common()
    http = http or common.Http(cache / "http", offline=args.offline, log=print)
    names = args.source or list(SOURCES)
    ctxs = [run_source(common, n, args, http, repo) for n in names]
    print("summary:")
    for ctx in ctxs:
        c = counts(common, ctx)
        main_counts = ", ".join(f"{k} {c.get(k, 0)}" for k in ("new", "changed", "removed"))
        rest = ", ".join(f"{k} {v}" for k, v in sorted(c.items()) if k not in ("new", "changed", "removed"))
        print(f"  {ctx.source.NAME}: {main_counts}{'; ' + rest if rest else ''}; "
              f"{len(set(ctx.written))} files written; {ctx.seconds:.0f} s")
    print(f"  requests: {http.requests}")
    if args.apply and not args.step or args.step == "apply" and args.apply:
        print(f"  check: {finish(repo, names, print)}")
    else:
        print("  check: not run (nothing applied)")
    failed = any(
        getattr(ctx, "failed", False)
        or getattr(ctx, "convert_errors", ())
        or any(e.get("state") == "failed" and e.get("retryable") for e in common.read_jsonl(ctx.dir / "plan.jsonl"))
        for ctx in ctxs
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
