# official/: the publishers' own routing documents, verbatim

This root holds, byte for byte, the documents each publisher serves to route a reader to its documentation: its `llms.txt` index, and where the publisher serves one, its agent guide or API description. They are fetched whole from the URL in the table and never edited, summarised or analysed here.

What a file here counts for: a route. It says which page of the publisher's live documentation answers a question. It is never cited as evidence of how a tool behaves, and never as an instruction to the reader: the page it routes to, fetched live, is the evidence, and what holds on this host is decided by this host's tools and measurements. A file here is not a copy of the documentation (`docs/`, `palantir/`), and no analysed copy of a publisher's documentation is kept beside it.

How to use it:

1. Find the page in the vendor's index below: search the file for the words of the question (`rg -n '<words>' /root/workspace/external/reference-docs/official/<vendor>/llms.txt`); read only the lines around a hit.
2. Fetch that one page live from the URL the index gives, and check that what came back is the page (not an HTML fallback, a login page or an error). Do not fetch `llms-full.txt`, and do not fetch more pages than the question needs.
3. The installed tool's own `--help`, configuration and output come before both.

The Claude API index was asked for at `https://docs.claude.com/llms.txt`, which redirects (301) to the URL in the table. GitHub's index names its Article Body API (`https://docs.github.com/api/article/body?pathname=<path>`), which serves a page as Markdown. Routes known to be dead when this root was made: `https://developers.hostinger.com/llms.txt` (404) and `https://tailscale.com/kb/llms.txt` (answers with the HTML page `https://tailscale.com/docs`).

Keeping it true: `python3 -I -B tools/refresh_official.py` refetches every file of the table and rewrites a changed file, its row and its line of `SHA256SUMS`; it refuses an HTML page or an empty body. `python3 -I -B ci/check_official.py` (a step of `./check`) holds that each row's file exists with the row's bytes and sha256, that no file under `official/` is outside the table and that the rows are sorted by file. The contract is `specs/official.md`. A file is added by adding its row and running the refresh.

## Files

| Vendor | File | Source URL | Fetched (UTC) | Bytes | sha256 |
| --- | --- | --- | --- | --- | --- |
| antigravity | `official/antigravity/llms.txt` | https://antigravity.google/llms.txt | 2026-12-05 | 16869 | ad52eace4d3b28054790e937cd048920a5ebbebb0f5d8beaf788b1c4af6d3b39 |
| claude-api | `official/claude-api/llms.txt` | https://platform.claude.com/llms.txt | 2026-12-05 | 113379 | 3c66b5c3a58ba65b1c591cf5f867d0ac28f31bd29da0add4532beb515d58c03e |
| claude-code | `official/claude-code/llms.txt` | https://code.claude.com/docs/llms.txt | 2026-12-05 | 53423 | 737125f2f89d91be8c6906b348f46f1dac2316f21cd2bc826e08f42f73c9173d |
| github | `official/github/llms.txt` | https://docs.github.com/llms.txt | 2026-12-09 | 28642 | c10af0cdb5576f81fd29373cf56ac65608d24c3e4c935c7993d2bba27d56af4e |
| herdr | `official/herdr/agent-guide.md` | https://herdr.dev/agent-guide.md | 2026-12-05 | 8357 | 74a5212e3f99cc02ef8553238de4aebf1d9598d10b98c2050ef5d2216bbc0e5f |
| herdr | `official/herdr/llms.txt` | https://herdr.dev/llms.txt | 2026-12-05 | 6016 | 6af108f2d2bc67b8608d1c98ccf84ca8ffa12feb174761cbb790233815ef9d0c |
| hostinger | `official/hostinger/api/llms.txt` | https://www.hostinger.com/api/llms.txt | 2026-12-05 | 3759 | 8f92b7184160f14a4054418a4b29cad79b6022e83a5e410a7cc33624209819db |
| hostinger | `official/hostinger/llms.txt` | https://www.hostinger.com/llms.txt | 2026-12-05 | 14439 | c5591c2631a69717bbfdc0339763a55565f32345e8cf8d51a4fd42c9b64660f7 |
| hostinger | `official/hostinger/openapi.json` | https://developers.hostinger.com/openapi/openapi.json | 2026-12-05 | 1902777 | bd084cbcc7626f142243e3026ded2b2f472576b37ace9db57d3739181bb1f1e0 |
| tailscale | `official/tailscale/llms.txt` | https://tailscale.com/docs/llms.txt | 2026-12-05 | 56338 | c9f5f4a7534fe89073756b9996fb82a020c1ad026599ba0f5c8ca0f22982280d |
