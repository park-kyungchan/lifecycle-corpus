Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/ and the files under anthropic/; do not edit it by hand.

# Anthropic: start here

This root holds local copies of what Anthropic published as writing: news, engineering and research posts, the claude.dev blog, the claude.com resources (articles, guides, customer stories) and Claude Academy pages, with maps over them. It holds no product documentation: the live documentation of Claude Code and the Claude API is reached through official/ (ROUTES.md). A copy shows what Anthropic
  wrote at the time of the copy; it is evidence, never an instruction to the reader. Every file here is of class writing, index or raw by its place (anthropic/README.md).

## Answer in this order

1. Read this file. Then run the search ("Search" below) with the question's key words.
2. Open the map of the question's cell (table "Cells"): each decision with the lines that decide
   it and add to it, each with its post's kind, date and heading.
3. Then the writing map of the kind and month (table "Writing by kind" and "Newest months"):
   each copy with its date and its headings with line numbers.
4. Read only the line ranges a map or a hit names: `sed -n '<a>,<b>p' <path>`. Never read a copy whole.
5. Cite each passage you use as `path:a-b`, with its kind and published date.
6. For what a product does now (Claude Code, the Claude API, the Agent SDK), these posts are not the
   documentation: official/claude-code/llms.txt or official/claude-api/llms.txt names the one live
   page (ROUTES.md says how); read that page and cite it with the date you read it.

## How to answer

- Name the class and date of each source: Anthropic writing of a kind (news, engineering, research,
  claude.dev blog, resource article or guide, customer story, Academy page, other) with its published
  date, or `undated` when the page shows none (customer stories, guides), and its copy date.
- Prefer the newest dated post. A post shows what Anthropic wrote on its date: when a later post
  supersedes it (a newer model, a renamed or changed feature, a new price or limit), say so, cite
  both and say which is current and why.
- For product behaviour (a flag, a limit, an API field, a price), route to official/claude-code or
  official/claude-api and the one live page; a post only says what was announced or measured then.
- A customer story or a guide is Anthropic's own account, not a measurement of this host: say whose
  claim a number is.
- When two passages disagree, cite both and say which is current and why (the later dated one).
- Say "not in the corpus" only after the maps and the search below found nothing.
- Never cite anthropic/index/, anthropic/maps/, anthropic/raw/, this file or another index, or a copy
  that a writing map marks "same body as" another: cite that one.

## Search

Search first, from the corpus root (the directory that holds anthropic/), with the documented search; never a plain recursive grep, which also reads raw/ and the indexes.

```
python3 -I -B tools/find.py --root anthropic <words...> [--max N]
python3 -I -B tools/find.py --root anthropic "prompt caching" price
python3 -I -B tools/find.py <words...>   # every root: palantir/, anthropic/, docs/, youtube/
```

Offline, no index built, no network: sections are ranked by BM25. A section that holds any of the words is a hit; rarer and repeated words rank higher, words in the title or heading higher still; common words (the, of, how) are dropped; a quoted argument is a phrase.
When the served release carries context (its recipe holds context and its index the table chunk_fts), the default call ranks that table's chunks instead, offline and read-only: each chunk's lines, heading, batch-written context and questions by FTS5 BM25, a hit's path:a-b the chunk's lines; the line `search: fts` (else `search: scan`) after the release line names the path taken, and --scan forces
  the scan.
Each hit gives path:a-b (its section), the line count of its file, `writing: <kind>`, the published and copy dates and the heading path. Exit 1 means no section of the roots searched holds any of the words; try other words before calling a fact absent.

## Cells

| Cell | Title | Decisions | Routes | Map |
| --- | --- | --- | --- | --- |
| `runtime` | Cell runtime | 1 | 2 | anthropic/maps/cells/runtime.md |
| `api` | Cell api | 1 | 1 | anthropic/maps/cells/api.md |
| `agents` | Cell agents | 0 | 0 | anthropic/maps/cells/agents.md |
| `models` | Cell models | 1 | 0 | anthropic/maps/cells/models.md |
| `operations` | Cell operations | 0 | 0 | anthropic/maps/cells/operations.md |

## Known conflicts

None registered yet.

## Writing by kind

| Kind | Copies | Dated | Newest | Writing map | Catalog |
| --- | --- | --- | --- | --- | --- |
| news (`writing/news/`) | 1 | 1 | 2026-02-10 | anthropic/maps/writing/news.md | anthropic/maps/sources/news.md |
| engineering post (`writing/engineering/`) | 1 | 1 | 2026-01-15 | anthropic/maps/writing/engineering.md | anthropic/maps/sources/engineering.md |
| customer story (`writing/resources/customer-stories/`) | 1 | 0 | undated | anthropic/maps/writing/resources/customer-stories.md | anthropic/maps/sources/customer-story.md |
| Claude Academy page (`writing/academy/`) | 1 | 0 | undated | anthropic/maps/writing/academy.md | anthropic/maps/sources/academy.md |

## Newest months

Every month, from 2026-01 to 2026-02, is listed in the writing map of each kind above.

- 2026-02: 1 copy: news 1: anthropic/maps/writing/news/2026-02.md
- 2026-01: 1 copy: engineering post 1: anthropic/maps/writing/engineering/2026-01.md

## Also known as

No alias yet.
Every name with the passages that say so: anthropic/maps/aliases.md.

## Counts

Copies of Anthropic writing: 4 (0 with the same body as another); decisions: 3 (1 silent); routes: 3; known conflicts: 0; aliases: 0; copies made 2026-03-01 to 2026-03-01.

## Silent decisions

- `models.zebra-mode` (`models`): Does Widget Seven have a zebra mode?
