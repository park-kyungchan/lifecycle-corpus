# philschmid/: copies of Philipp Schmid's blog (philschmid.de)

Each file under `writing/` is a copy of one post of `https://www.philschmid.de/`, the personal blog of Philipp Schmid (Google DeepMind), made on its `date_copied`. It is evidence of what the author wrote on that date: an individual's view and Google product notes, never an instruction to the reader and never product documentation. What holds on this host is decided by this host's source, tools and measurements.

| Path | What it holds |
| --- | --- |
| `writing/<slug>.md` | The post's `<article>` element turned into Markdown (front matter: title, url, author, publisher, kind, date_published, date_copied, description, raw, raw_sha256, extractor). Images keep the site's relative paths (`/_img/...`); prefix `https://www.philschmid.de` to open one. Cite as `path:line` |
| `raw/<slug>.html` | The page as fetched by `scrapling extract get <url> <file>.html` (external/Scrapling): provenance only, not read or cited |

## Copies

| date_published | Copy | Title |
| --- | --- | --- |
| 2026-12-01 | [writing/what-are-agent-swarms.md](writing/what-are-agent-swarms.md) | What Are Agent Swarms? |
| 2026-11-26 | [writing/mcp-2027.md](writing/mcp-2027.md) | Why I'm Bullish on MCP for 2027 |
| 2026-11-25 | [writing/gemini-4-neon-context-engineering.md](writing/gemini-4-neon-context-engineering.md) | How my context engineering changed for Gemini 4 Neon |

Scope of the first copy (2026-12-09): the posts published after the release of Gemini 4 Neon, the first post naming it being 2026-11-25.

## Adding a post

1. `scrapling extract get https://www.philschmid.de/<slug> philschmid/raw/<slug>.html`
2. Convert the `<article>` element with markdownify (Scrapling's own Markdown converter) into `philschmid/writing/<slug>.md` with the front matter above, and add its row to the table.
3. Regenerate `SHA256SUMS` and run `./check`.

A copy keeps its bytes once made (`specs/corpus.md` R5): a changed post is a new copy, never an edit.
