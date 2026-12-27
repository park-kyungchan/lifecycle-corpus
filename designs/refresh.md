# Design: the refresh of the roots

Unit R-1 ("refresh tooling"). The harvesting of each root was done once, by scripts in scratch directories (the Palantir gap plan, the collection of Anthropic's writing, the blog unit u9b, the YouTube transcripts); a refresh must be reproducible from this repository and runnable by one runtime-agnostic skill. The contract is `specs/refresh.md`.

## 1. Sources

| Source | Root and records | Listing | Fetch |
| --- | --- | --- | --- |
| palantir-docs | `palantir/docs/`, `pages.jsonl` | the docs' own navigation (`navBarProps` categories, `sidebarNavProps` pages); the sitemap of `/docs/` stops at 5,000 URLs, mostly translations | `www.palantir.com` directly |
| palantir-blog | `palantir/writing/blog/`, `sources.jsonl` kind blog | `blog.palantir.com/sitemap/sitemap.xml` and `/feed` (both answer) | Wayback `id_` snapshot, else the feed |
| palantir-talks | `palantir/talks/`, `sources.jsonl` kind talk-video | playlists pages of `@palantirtech`, `@palantirdevelopers` and their conference playlists | none: a report |
| anthropic | `anthropic/writing/`, `sources.jsonl` | sitemaps of `www.anthropic.com`, `claude.com`, `claude.dev`, filtered to the collection's scope | directly |
| youtube | `youtube/<channel>/` (`cloudxberry`, `aidotengineer`, `palantirdev`) | the `*.info.json` of yt-dlp dl directories (`--dl`) | none: yt-dlp elsewhere |

## 2. Steps

`tools/refresh_all.py` runs, per source module of `tools/refresh/`, the steps of `tools/refresh/common.py`:

1. discover: the listing, into `<cache>/<source>/discovered.jsonl` (URL, kind, date, title).
2. diff: listed against known, one state a URL (new, uncopied, recheck, changed, unchanged, removed, unlisted, excluded, failed), into `plan.jsonl`. Changed is decided by bytes, never by a date: the converted copy's body (after the front matter, whose `date_copied` always differs) against the copy's; for the docs, `tools/pages.py compare`. Delta-first defaults keep routine refreshes fast: `palantir-docs` fetches only `new` and `uncopied` pages unless `--recheck`; `anthropic` rechecks only copies with sitemap `lastmod` later than copy date (undated pages such as `claude.com` are counted in `not compared: N` and checked with `--recheck`); `palantir-blog` never rechecks unless `--recheck`. `--url` restricts discovery, fetch, convert, apply, and registry writes to the named URL(s).
3. fetch: new, uncopied, then recheck, at most `--limit`, into `raw/`, by curl, polite (robots.txt, one request a second per host, a generic User-Agent, `--connect-timeout 15`). Transient failures (`status` null, 429, 5xx) are never cached; refused 200 responses marked `retryable` (truncated HTML, no-post blog snapshot, missing `__NEXT_DATA__`) are invalidated right before refetching online (never during `convert` or `--offline`). Sitemaps are parsed strictly as XML; any `COMPLETE = True` discovery failure aborts before apply.
4. convert: by the converters that made the copies, so an unchanged page gives the copy's bytes: `tools/pages.py` (docs: extract, releases, api; blog: blog) and `tools/refresh/anthropic_html.py` (the collection's `conv.py`, `extract.py`, `pt.py` and the page logic of `build.py`, logic unchanged; the scripts stay in `anthropic/raw/fetch-logs/` as provenance).
5. diff again, then apply (only with `--apply`, after all requested sources have succeeded at `discover`): new copies with their manifest, `pages.jsonl`/`sources.jsonl` records and a fetch log under `<root>/raw/fetch-logs/` (recording actual `free_path` copy destinations); changed copies through `tools/refresh.py`, `--root palantir|anthropic` (the superseded copy kept, `changes.jsonl`); the manifest records of index files resealed; the lines of `SHA256SUMS`. Then `--render` runs only for roots with written files; `./check` is run separately via `ap check` or hosted GitHub `rust` (not inside `refresh_all.py`).

Every step has `--dry-run` (`--step <step> --dry-run`, or the whole run): the listing is read, nothing else fetched, nothing written in the repository, the delta printed. The cache makes a run deterministic and resumable: a file there is not fetched again unless it was invalidated as a refused 200 response marked `retryable`; a new refresh takes a new cache.

## 3. Blocked hosts and their workarounds

- `blog.palantir.com` posts: Cloudflare's bot check answers curl. The post is read from the Wayback Machine at `https://web.archive.org/web/<year>id_/<url>` (`id_`: the page as archived, without the archive's toolbar; curl `--compressed`), which is what worked for unit u9b; a post too new for a snapshot is read from the publication's RSS feed (`tools/pages.py blog --rss`). The sitemap and the feed themselves answer.
- YouTube: `/feeds/videos.xml` is disallowed by robots.txt, so talks are listed from the playlists pages (`ytInitialData`, the first 100 videos of a playlist); captions need yt-dlp: they are fetched on another machine and only consumed here.
- The Wayback Machine has no robots.txt (404): all allowed.

## 4. What stays manual

- Transcribing a talk (captions by yt-dlp, else speech recognition) and writing its session file; the talks report only lists new videos by playlist.
- Running yt-dlp for the YouTube channels; `tools/youtube_build.py` converts the dl directories (preserving existing `gemini-vertex` multimodal transcripts, captionless `INDEX.md` rows, and README kept-list lines).
- Reviewing the delta and applying it in a pull request: `--apply` changes the repository; routes into a replaced copy are re-found by `tools/rebase.py` and confirmed by a reviewer; a removed page's copy is kept until a reviewer retires it.
- Palantir site pages, whitepapers, community threads and Anthropic Academy pages: outside every listing (`unlisted`).
