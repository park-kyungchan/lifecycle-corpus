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
| `runtime` | Runtime: Claude Code and agent CLIs on the host | 25 | 104 | anthropic/maps/cells/runtime.md |
| `api` | API: the Claude API from a program | 23 | 88 | anthropic/maps/cells/api.md |
| `agents` | Agents: design, subagents, Agent SDK, managed agents, MCP | 26 | 126 | anthropic/maps/cells/agents.md |
| `models` | Models: choice, capabilities, prompting, evals | 24 | 120 | anthropic/maps/cells/models.md |
| `operations` | Operations: security, cost, governance, deployment, observability | 25 | 97 | anthropic/maps/cells/operations.md |

## Known conflicts

| Fact | Current | Map |
| --- | --- | --- |
| Whether a long-running coding harness needs fresh-context sessions or context resets beyond compaction. | With Opus 4.5 and later, run one continuous session with compaction; context resets are dead weight | anthropic/maps/cells/agents.md |
| Whether to give Claude examples (few-shot, example usage in tool definitions) in an agent's prompt and tool descriptions. | For Claude 5 generation models, prefer expressive tool/parameter design and short descriptions over examples | anthropic/maps/cells/agents.md |
| The release stage of outcomes and multiagent orchestration in Claude Managed Agents. | Outcomes and multiagent orchestration are in public beta | anthropic/maps/cells/agents.md |
| Whether pairing a cheaper executor with a stronger advisor model beats the executor alone for the cost. | Treat the advisor as unproven for your workload: measure the executor consult rate and evaluate against the executor alone before adopting | anthropic/maps/cells/api.md |
| Whether a request can force Claude to call a tool with tool_choice of type any or tool. | On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it | anthropic/maps/cells/api.md |
| Whether prompts over 200K tokens in the 1M context window cost a long-context premium and need a beta. | No long-context premium on current models except Haiku 5.5, whose price rises for prompts over 100K tokens; no beta header needed | anthropic/maps/cells/api.md |
| How a request sets how much Claude thinks: a fixed thinking token budget or adaptive thinking with an effort level. | Adaptive thinking controlled by an effort level; manual budget_tokens is retired on current models | anthropic/maps/cells/api.md |
| Whether Fable models can be used with zero data retention. | ZDR for eligible enterprise customers via Enterprise Frontier Safeguards (private beta); 30-day retention for other customers | anthropic/maps/cells/models.md |
| Which API accounts preserved thinking (the anti-distillation rule on edited prior context) applies to. | All API accounts | anthropic/maps/cells/models.md |
| The price of a Sonnet 5.5 cache read per million tokens. | $0.10 per million tokens | anthropic/maps/cells/models.md |
| Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more. | Remove thinking-steering lines and use the effort setting on current models | anthropic/maps/cells/models.md |
| The release stage, audience and model of Claude (Code) Security. | Claude Security in public beta for Claude Enterprise, powered by the full model family including Claude Mythos, with continuous scans | anthropic/maps/cells/operations.md |
| Whether Claude Cowork activity is captured by the Compliance API. | Compliance API covers Cowork (desktop, web, mobile) and Claude Code (CLI, desktop), generally available | anthropic/maps/cells/operations.md |
| Whether a customer EDR sensor can see inside the Claude Cowork virtual machine. | Admins can run their organization's EDR sensor inside the local Cowork VM (beta, macOS and Windows, detection mode; not cloud sessions) | anthropic/maps/cells/operations.md |
| The release status of inference hooks for Claude Enterprise. | generally available | anthropic/maps/cells/operations.md |
| Whether the Usage Policy prohibits personalized voter and campaign targeting as such. | No blanket prohibition; deceptive targeting and misuse of voters' personal data remain prohibited (policy effective November 12) | anthropic/maps/cells/operations.md |
| Which plans can run Claude Code cloud sessions (Claude Code on the web) and on what terms. | Cloud sessions come with Pro, Max, Team and Enterprise plans at no separate compute charge | anthropic/maps/cells/runtime.md |
| Release status and typical duration of the managed Code Review service for Claude Code. | Generally available for Team and Enterprise; most reviews finish in 6-10 minutes | anthropic/maps/cells/runtime.md |
| Whether changing the effort level in the middle of a Claude Code conversation breaks the prompt cache. | Depends on setup: on Opus 5.5 / Fable 5.1 with an API key or subscription it keeps the cache; on a cloud provider or gateway, or a top-level change on Sonnet 5.5, it breaks it | anthropic/maps/cells/runtime.md |
| Whether to tune effort per task or keep it as a general preference. | Vary effort by task (medium to start, low where the result is quickly checked, higher where a gain was measured) and retest it on each new model | anthropic/maps/cells/runtime.md |
| The default permission behavior of Claude Code (ask before each modifying action vs auto mode). | Auto mode is the default for new Claude Code sessions on Pro, Max, Ultra and Team plans (opt-in on Enterprise and cloud platforms at publication) | anthropic/maps/cells/runtime.md |

## Writing by kind

| Kind | Copies | Dated | Newest | Writing map | Catalog |
| --- | --- | --- | --- | --- | --- |
| news (`writing/news/`) | 289 | 289 | 2026-12-21 | anthropic/maps/writing/news.md | anthropic/maps/sources/news.md |
| engineering post (`writing/engineering/`) | 30 | 30 | 2026-11-25 | anthropic/maps/writing/engineering.md | anthropic/maps/sources/engineering.md |
| research post (`writing/research/`) | 205 | 205 | 2026-12-23 | anthropic/maps/writing/research.md | anthropic/maps/sources/research.md |
| claude.dev blog post (`writing/blog/`) | 25 | 25 | 2026-12-21 | anthropic/maps/writing/blog.md | anthropic/maps/sources/blog.md |
| resource article (`writing/resources/articles/`) | 327 | 327 | 2026-12-21 | anthropic/maps/writing/resources/articles.md | anthropic/maps/sources/resource-article.md |
| resource guide (`writing/resources/guides/`) | 145 | 0 | undated | anthropic/maps/writing/resources/guides.md | anthropic/maps/sources/resource-guide.md |
| customer story (`writing/resources/customer-stories/`) | 310 | 0 | undated | anthropic/maps/writing/resources/customer-stories.md | anthropic/maps/sources/customer-story.md |
| Claude Academy page (`writing/academy/`) | 8 | 0 | undated | anthropic/maps/writing/academy.md | anthropic/maps/sources/academy.md |
| other page (`writing/other/`) | 9 | 2 | 2026-12-15 | anthropic/maps/writing/other.md | anthropic/maps/sources/other.md |

## Newest months

Every month, from 2021-05 to 2026-12, is listed in the writing map of each kind above.

- 2026-12: 62 copies: news 10: anthropic/maps/writing/news/2026-12.md; research post 17: anthropic/maps/writing/research/2026-12.md; claude.dev blog post 4: anthropic/maps/writing/blog/2026-12.md; resource article 30: anthropic/maps/writing/resources/articles/2026-12.md; other page 1: anthropic/maps/writing/other/2026-12.md
- 2026-11: 47 copies: news 4: anthropic/maps/writing/news/2026-11.md; engineering post 3: anthropic/maps/writing/engineering/2026-11.md; research post 10: anthropic/maps/writing/research/2026-11.md; claude.dev blog post 5: anthropic/maps/writing/blog/2026-11.md; resource article 25: anthropic/maps/writing/resources/articles/2026-11.md
- 2026-10: 64 copies: news 18: anthropic/maps/writing/news/2026-10.md; engineering post 1: anthropic/maps/writing/engineering/2026-10.md; research post 17: anthropic/maps/writing/research/2026-10.md; claude.dev blog post 4: anthropic/maps/writing/blog/2026-10.md; resource article 24: anthropic/maps/writing/resources/articles/2026-10.md
- 2026-09: 46 copies: news 6: anthropic/maps/writing/news/2026-09.md; research post 10: anthropic/maps/writing/research/2026-09.md; claude.dev blog post 6: anthropic/maps/writing/blog/2026-09.md; resource article 24: anthropic/maps/writing/resources/articles/2026-09.md
- 2026-08: 43 copies: news 7: anthropic/maps/writing/news/2026-08.md; research post 6: anthropic/maps/writing/research/2026-08.md; resource article 30: anthropic/maps/writing/resources/articles/2026-08.md
- 2026-07: 49 copies: news 16: anthropic/maps/writing/news/2026-07.md; research post 7: anthropic/maps/writing/research/2026-07.md; claude.dev blog post 1: anthropic/maps/writing/blog/2026-07.md; resource article 25: anthropic/maps/writing/resources/articles/2026-07.md

## Also known as

Anthropic Insights (formerly Clio) · Claude Agent SDK (formerly Claude Code SDK) · Claude Code (formerly Claude CLI) · Claude Data (formerly Dashboards) · Claude Security (formerly Claude Code Security) · Cloud sessions (formerly Claude Code on the web)
Every name with the passages that say so: anthropic/maps/aliases.md.

## Counts

Copies of Anthropic writing: 1348 (0 with the same body as another); decisions: 123 (0 silent); routes: 535; known conflicts: 21; aliases: 9; copies made 2026-12-05 to 2026-12-25.

## Silent decisions

None.
