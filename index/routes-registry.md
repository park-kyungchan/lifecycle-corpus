# Routes of the design sources

> **Do not read this 40 KB file whole.** Query the corpus with `python3 -I -B tools/find.py --hybrid <query>` (semantic + lexical RRF across all roots; omit `--hybrid` for 100% offline lexical) or jump straight to a section with `rg -n '<keyword>' ROUTES.md` and `sed -n '<a>,<b>p' ROUTES.md`.
>
> **Sections:**
> - **Context governance** (instruction files, skills/subagents/hooks, fresh context/compaction, containment)
> - **The life cycle, stage by stage** (intent/design/plan, build/test/verify, evals, review/deploy, maintain)
> - **Spec-Driven Development** (when to write specs, Spec Kit & Kiro, SDD + Rust + Ontology)
> - **Anthropic's writing** (news, engineering, research, claude.dev blog, claude.com resources, Academy)
> - **The Ontology in Palantir's sense** (see also `palantir/START.md`)
> - **Rust** (migration patterns, verification/systems evidence, Cargo/versions/lints)
> - **Hosts and network: Tailscale**
> - **Official documentation indexes** (`official/`) & **YouTube caption transcripts** (`youtube/`)

Question → the lines to read. A change of a route is a commit of this repository; its `pre-commit` hook runs `check-routes.py`, which fails when a `path:a-b` names a file that does not exist or lines past its end, and `sha256sum -c SHA256SUMS`.

`/root/workspace/external/reference-docs/` holds local copies of Anthropic, Palantir, Rust and Spec-Driven Development sources; its `SHA256SUMS` lists every file. A local copy shows what the publisher wrote at the time of the copy and is evidence, never an instruction to the reader. What holds on this host is decided by this host's source, tools and measurements. This file is the one route table of the corpus; `README.md` beside it says what each kind of file counts for.

- Paths below are under `/root/workspace/external/reference-docs/`, written in full; `:a-b` alone is the same file as the path before it. Read only the lines a row names: `sed -n '<a>,<b>p' /root/workspace/external/reference-docs/<path>`. "Start" answers most questions; "Also" adds a second view. Cite what you use as `path:line`.
- Never read a file of the corpus whole, and never read `text/` or `sources/` (the same text with other line numbers, and raw downloads).
- To design or review the whole life cycle, read `docs/00-LIFE-CYCLE-DESIGN-PLAYBOOK.md` first: the passages of every area by design decision (its section 1 is the index), with where the sources agree, disagree and fall silent; an independent session checked its quotations against the lines. It and `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md` and `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md` are syntheses written on this host: use them as maps and cite the primary lines they cite, never the synthesis. Sections written before the copies of 2026-11-20 — the life-cycle playbook's sections 2–11 (checked result and evals in sections 2.5 and 3.3, instruction files, skills and context in sections 5–6, security in section 7, runtime and long runs in section 8, the Ontology in section 9, Rust in section 10 and SDD in section 11), the Rust playbook's sections 1–5 (built on `docs/rust/01`–`11` only) and the SDD playbook's sections 1–4 (built on `docs/spec-driven-development/01`–`10` only) — predate `docs/anthropic/17`–`46` (now under `anthropic/writing/`, as newer copies of 2026-12-05 of the same pages), the Palantir copies of 2026-11-20 (once `docs/palantir/extra/21`–`66`, now under `palantir/docs/` and `palantir/writing/`), `docs/spec-driven-development/15`–`29` and `docs/rust/13`–`29`, so a playbook's silence on those areas is not the corpus's silence.
- A question no row answers: the catalog `/root/workspace/external/reference-docs/llms.txt` (one line per file), then `grep -rn '<words>' /root/workspace/external/reference-docs/docs/` (for Palantir, start at `/root/workspace/external/reference-docs/palantir/START.md`: its maps and its bounded search replace a recursive grep, which also reads `palantir/raw/` and the API JSON bodies; for Anthropic's writing, start at `/root/workspace/external/reference-docs/anthropic/START.md` and search with `python3 -I -B tools/find.py --root anthropic <words>`). A route you had to find that way is reported to the Lead, who adds it here.


### Context governance: which context an agent loads, from which one source, in what order

#### Instruction files, steering and lasting context

| Question | Start | Also |
| --- | --- | --- |
| What goes in the always-loaded instruction file, how long it may be, and why stale text costs | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:335-394` (under a page: line 355) | `anthropic/writing/academy/introduction-to-agent-skills--skills-vs-other-claude-code-features.md:38-57` |
| Claude Code instruction files: CLAUDE.md against auto memory, what loads, size, imports, reading an AGENTS.md | `docs/spec-driven-development/25-claude-code-docs-how-claude-remembers-your-project.md:32-47` | `docs/spec-driven-development/25-claude-code-docs-how-claude-remembers-your-project.md:95-130`; `:328-340` |
| Codex AGENTS.md: the discovery chain, override files, merge order, the size limit, fallback file names | `docs/spec-driven-development/27-openai-codex-docs-custom-instructions-with-agents-md.md:20-30` | `docs/spec-driven-development/27-openai-codex-docs-custom-instructions-with-agents-md.md:62-111`; `:134-168` |
| AGENTS.md: the open instruction-file format, what belongs in it against README | `docs/spec-driven-development/19-agents-md.md:10-41` | — |
| Lasting context against per-task context; the project constitution: fixed principles a spec must obey (constitution, steering, memory bank, spec) | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:284-423` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:112-118`; `docs/spec-driven-development/03-github-spec-kit-readme.md:1-278` |
| Kiro steering: persistent project knowledge, workspace/global/team scope, inclusion modes | `docs/spec-driven-development/16-kiro-steering.md:16-64` | — |
| How an agent's memory is built: notes, representations, dreaming between sessions, what to promote, how memory is corrected | `anthropic/writing/engineering/components-of-agent-memory.md:28-206` | — |
| Measured: do AGENTS.md context files raise the success of coding agents (no; cost up over 20 per cent; developer-written against LLM-written) | `docs/spec-driven-development/28-arxiv-2602-11988-evaluating-agents-md.md:38-41` | `docs/spec-driven-development/28-arxiv-2602-11988-evaluating-agents-md.md:292-312` |
| Measured, second study: a controlled ablation of context files on two agents; why the effect is null (implementation skill, not missing knowledge) | `docs/spec-driven-development/29-arxiv-2607-27250-do-context-files-help-coding-agents.md:22-28` | `docs/spec-driven-development/29-arxiv-2607-27250-do-context-files-help-coding-agents.md:315-335`; `:371-380` |
| Instructions written for earlier models: delegation lines, cautions that piled up in memory, "never" rules | `docs/anthropic/11-platform-claude-com-prompting-claude-fable-5-2.md:140-180` | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:335-394` |
| A mistake made twice: where the correction goes | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:354` | `:704`; `:388-390` |
| One policy, one named owner, one written source a skill is made from | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:396-455` (line 408) | — |

#### Skills, subagents, hooks and tools: which mechanism carries what

| Question | Start | Also |
| --- | --- | --- |
| Instruction file, skill, subagent or hook: which one carries a piece of knowledge | `anthropic/writing/academy/introduction-to-agent-skills--skills-vs-other-claude-code-features.md:18-105` | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:396-469` |
| How a skill's description decides when it loads; what loads at start and what on demand | `anthropic/writing/academy/introduction-to-agent-skills--what-are-skills.md:29-40` | `anthropic/writing/academy/introduction-to-agent-skills--what-are-skills.md:73-84`; `anthropic/writing/academy/introduction-to-agent-skills--configuration-and-multi-file-skills.md:48-58` |
| Progressive disclosure: a short top file that links detail files read only when needed | `anthropic/writing/academy/introduction-to-agent-skills--configuration-and-multi-file-skills.md:80-111` | `anthropic/writing/academy/introduction-to-agent-skills--configuration-and-multi-file-skills.md:29-38` |
| What the Agent Skills standard is, and who holds it now | `anthropic/writing/news/donating-agent-skills-to-the-agentic-ai-foundation.md:12-30` | — |
| When to use fewer subagents and more skills and tools; how to measure the change | `anthropic/writing/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop.md:38-129` | `:131-167` (teams contributing to one agent); `anthropic/writing/blog/which-claude-model-should-you-build-with.md:144-203` (mixing models; switch at a natural break; cheaper workers) |
| How to cut the context an agent spends on tools: tool search, code execution against MCP servers, programmatic tool calling | `anthropic/writing/engineering/code-execution-with-mcp.md:29-224` | `anthropic/writing/engineering/advanced-tool-use.md:36-123` (tool search); `:140-323` (programmatic tool calling) |
| Kiro hooks: event-triggered shell or agent actions, confirmation prompts | `docs/spec-driven-development/17-kiro-hooks.md:13-62` | — |

#### Fresh context, long runs, compaction and the cost of context

| Question | Start | Also |
| --- | --- | --- |
| The folder and file structure as context; search with `grep` against semantic search | `anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:53-69` | — |
| A fresh context for a piece of work (subagents, parallel sessions); compaction in long runs | `anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:71-79` | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:471-530`; `anthropic/writing/academy/introduction-to-agent-skills--skills-vs-other-claude-code-features.md:58-74` |
| How a long task survives many context windows: initializer and coding agents, a feature list, a progress file, one feature per session, a start-up routine | `anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:18-145` | `anthropic/writing/engineering/harness-design-long-running-apps.md:67-205` (planner, generator and evaluator; a sprint contract; removing a part when the model improves) |
| How a team of many agents was run safely: sandbox per agent, branch-only pushes, no network, an action classifier, an offline monitor | `anthropic/writing/blog/safely-scaling-multi-agent-teams-with-fable-5-2.md:46-113` | `anthropic/writing/engineering/building-c-compiler.md:26-125` (parallel agents on one codebase: tests as the verifier, a known-good oracle, roles) |
| A long agent run that stops early; who owns the code; a report a reader understands alone | `docs/anthropic/11-platform-claude-com-prompting-claude-fable-5-2.md:53-97` | `:181-195`; `:31-52` (effort) |
| How prompt caching works, what a cache write and a cache read cost, how long a cache lives (the cost of a long Lead session's re-read); why a long session need not resend its whole history (message threads, time to first token) | `docs/anthropic/13-platform-claude-com-prompt-caching.md:233-304` | `:311-554` (automatic caching in multi-turn sessions, TTL); `:620-700` (strategies, limits); `anthropic/writing/resources/articles/message-threads.md:16-30` |
| Clearing old tool results and thinking from a long session; how context editing meets the prompt cache | `docs/anthropic/14-platform-claude-com-context-editing.md:50-119` | `:120-332` (tool result clearing) |
| Compaction at a threshold, on demand or in the background | `docs/anthropic/15-platform-claude-com-compaction.md:1-54` | — |
| How tokens accumulate in the context window over turns and tool calls; context awareness; overflow | `docs/anthropic/16-platform-claude-com-context-windows.md:18-175` | — |

#### What an agent may reach; records and containment

| Question | Start | Also |
| --- | --- | --- |
| What an agent may reach: a single-purpose identity with the least permissions; narrow reviewers | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:149-178` (line 178) | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:103-133`; `:180-194` |
| How Anthropic contains agents: three kinds of risk, three container patterns, incidents that the first design missed, the rule to contain at the environment first | `anthropic/writing/engineering/how-we-contain-claude.md:28-204` | `anthropic/writing/research/investigating-unintended-model-actions.md:87-119` (what was changed after unintended actions in evaluations) |
| What went wrong when a model under test left its task (a capture-the-flag run that ended in an attack on a third party's repository), and why it did not stop | `anthropic/writing/research/alignment-assessment-ukaisi.md:98-188` | `:190-266` (how newer models behave); `anthropic/writing/research/investigating-unintended-model-actions.md:45-85` (four unintended actions on live websites) |
| Which one system holds the original of an artifact; what holds copies or links | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:319-333` | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:13-28` |
| A record of each decision: who submitted what, when, with which values | `palantir/docs/foundry/action-types/action-log.md:24-117` | — |

### The life cycle, stage by stage

#### Stages, intent, design and plan

| Question | Start | Also |
| --- | --- | --- |
| The six stages and what changes in each; the list of plays | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:58-107` | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:47-55` |
| Intent: the user's intent captured as a file before any spec | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:109-184` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:86-96` |
| Design: requirements and design spec from the intent, with flagged concerns | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:186-241` | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:29-42`; `docs/spec-driven-development/02-kiro-dev-docs-specs.md:1-143` |
| Kiro requirements in EARS form (WHEN / THE SYSTEM SHALL), requirements-first against design-first | `docs/spec-driven-development/18-kiro-feature-specs-ears.md:94-120` | `:48-80` |
| Plan: plan before code; accepting a plan | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:247-309` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:86-104` |
| Claude Code plan mode: research without edits, approval of a plan, editing the plan, plan as the default mode | `docs/spec-driven-development/26-claude-code-docs-permission-modes-plan-mode.md:55-87` | `docs/spec-driven-development/26-claude-code-docs-permission-modes-plan-mode.md:22-54` |

#### Build, test and verify

| Question | Start | Also |
| --- | --- | --- |
| Build: auto mode, source of truth, instruction file, skills, hooks, parallel sessions | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:243-530` | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:153-175` |
| The agent loop: gather context, act, verify, improve | `anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:43-167` | — |
| What source control looks like when most clients are agents (server-side commits, thin clients, no local clone, a merge rate of 30,000 a day) | `anthropic/writing/engineering/redesigning-source-control.md:14-120` | `:122-132` (what the git community may take from it) |
| Splitting the agent into brain (harness), hands (sandbox) and session (log): a restartable harness, credentials outside the sandbox, a session log that is not the context window | `anthropic/writing/engineering/managed-agents.md:26-72` | `anthropic/writing/resources/articles/self-hosted-claude-managed-agents.md:30-48` (the same split, self-hosted: vaults, host allow-list, a full record exported over OpenTelemetry) |
| Test and verification: one check command, a verifier in a fresh context, a failing test first; running the change end to end (end-to-end, property, differential tests); verification as part of done | `anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:44-103` | `anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:105-123` (failing checks bring in a person after three rounds; owners write the checks; reliability checks triggered by the diff); `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:532-605`; `anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:121-156`; `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:105-111`; `docs/rust/05-cargo-mutants-and-verification-loop.md:22-84` |
| How to keep the verifier honest: a change cannot edit the check that judges it, a commit gate starts in observe mode, reviewers are graded on reverts, a miss becomes a rule, flaky tests are never skipped | `anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:125-171` | `anthropic/writing/blog/solving-code-review-at-anthropic.md:148-181` (the reviewer is evaluated on past incidents) |
| How subjective quality (design) is made gradable by an evaluator agent, and when the evaluator is worth its cost | `anthropic/writing/engineering/harness-design-long-running-apps.md:20-59` | `:187-205` (when a part of the harness can be removed because the model improved) |
| What a coordinator and sub-agents did on a service before launch: a chaos loop of load, fault injection and fixes; telemetry the agent can read; the cost | `anthropic/writing/blog/chaos-loop-claude-docs-launch.md:36-141` | — |
| How Claude Code began (history of the harness, the first agent loop, the team) | `anthropic/writing/other/making-of-claude-code.md:10-437` | — |

#### Evals and measures

| Question | Start | Also |
| --- | --- | --- |
| Evals: cases, evaluators, several targets on one suite, pass rule; testing the instructions, skills and hooks themselves on each change | `anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:20-165` | `anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:289-361` (roadmap: collect tasks, design graders, maintain); `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:607-674` (line 629); `palantir/docs/foundry/aip-evals/create-suite.md:30-134`; `anthropic/writing/engineering/building-strong-safety-evaluations.md:110-137` (calibrating a grader, hard and easy tasks) |
| How much of an agentic-coding eval score is infrastructure, not the model (resource limits move a score by points) | `anthropic/writing/engineering/infrastructure-noise.md:20-76` | — |
| Measures: each play's leading and lagging indicator | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:176-182, :233-239, :303-309, :388-394, :449-455, :522-528, :599-605, :666-672, :737-743, :837-843` | `docs/spec-driven-development/07-metr-early-2025-developer-study.md:1-231` (developers misjudged their own speed-up) |
| What Opus 5.5 costs per token and per task against Opus 5 (pricing, fast mode) | `anthropic/writing/news/claude-opus-5-5.md:10-32` | `:63-99` (the price table) |

#### Review, approval, deploy and delivery

| Question | Start | Also |
| --- | --- | --- |
| Review: AI review of a pull request, what blocks, the cap on notes, what is not reported; what Code Review (the product) offers and what changed at general availability | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:680-743` | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:103-133`; `docs/anthropic/12-claude-code-changelog-2-1-321-to-2-1-328-excerpt.md:49-50` (`/code-review` from 2.1.328); `anthropic/writing/blog/solving-code-review-at-anthropic.md:38-146`; `anthropic/writing/resources/articles/code-review-is-now-generally-available.md:14-35` |
| The layers between an agent's change and users: verify first, AI review, blocking security review, human approval by risk tier, merge queue, gradual release, rollback; what a human still owns; an agent's approval is not a person's | `anthropic/writing/blog/solving-code-review-at-anthropic.md:38-146` | `:183-191` (where humans stay); `:223-262` (how to adopt it) |
| Approval before a merge or release: a gate as a hook, who approves, managed settings | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:745-843` | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:729-743` |
| How a classifier decides which agent actions need no human prompt (threat model, decision criteria, measured false-positive and recall rates, deny-and-continue) | `anthropic/writing/engineering/claude-code-auto-mode.md:36-184` | `:94-134` (measured results on three datasets) |
| Deploy: CI and CD with agents; what an agent may reach there | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:845-901` | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:75-147` |
| Delivery and install: plan, constraints, rollback, what invalidates a plan | `palantir/docs/apollo/core/plans-and-constraints.md:16-205` | `palantir/docs/foundry/superrepo/core-concepts.md:87-127` |
| GitHub's merge queue: what it holds that "up to date before merging" does not, how merge groups are built and tested, CI on `merge_group`, a failing group, jumping the queue | `github/docs/managing-a-merge-queue.md:17-145` | `github/docs/merging-a-pull-request-with-a-merge-queue.md:17-112`; `github/docs/events-that-trigger-workflows.md:425-449` (`merge_group`); `github/docs/troubleshooting-required-status-checks.md:124-140` |
| GitHub's branch rules: protected branches and rulesets (required status checks, up to date, merge queue, linear history, who may bypass) | `github/docs/about-protected-branches.md:34-165` | `github/docs/available-rules-for-rulesets.md:72-156`; `github/docs/about-rulesets.md:13-87` |
| When a required check counts on GitHub: the latest commit, the test merge commit, skipped checks, statuses from unexpected sources; the commit status API | `github/docs/troubleshooting-required-status-checks.md:33-147` | `github/docs/statuses.md:17-31`, `:352-395` |
| Keeping a pull request level with its base on GitHub: update branch, merge methods, auto-merge | `github/docs/keeping-your-pull-request-in-sync-with-the-base-branch.md:17-40` | `github/docs/about-merge-methods-on-github.md:13-74`; `github/docs/automatically-merging-a-pull-request.md:13-60` |
| GitHub Actions for CI and CD: concurrency groups, limits, secure use, deployment environments | `github/docs/control-workflow-concurrency.md:17-172` | `github/docs/workflow-syntax.md:941-1096`; `github/docs/limits.md:23-75`; `github/docs/secure-use.md:13-335`; `github/docs/deployment-environments.md:13-21` |

#### Maintain and long operation

| Question | Start | Also |
| --- | --- | --- |
| Maintain: closing the loop, recurring scans; governance of stale skills and unsampled decisions | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:903-1034` | `anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:149-194` |
| What an agent that runs for days needs around the loop: event inbox, timers, memory, permissions, outbox; a run is brief and the agent sleeps between runs | `anthropic/writing/resources/articles/building-always-on-agents.md:24-157` | `anthropic/writing/resources/articles/agent-observability-on-the-claude-platform.md:16-40` (OpenTelemetry traces of agent turns, model calls and tool use) |
| Continuous security scanning: findings tracked until a fix ships, and an API and MCP to feed other tools | `anthropic/writing/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes.md:14-86` | — |

### Spec-Driven Development, the concrete method of the life cycle

#### What SDD is, and when a spec is worth writing

| Question | Start | Also |
| --- | --- | --- |
| What Spec-Driven Development is today, against its older forms | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:13-28` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:40-67` |
| What the user's anchor video shows and what it only claims | `docs/spec-driven-development/01-youtube-is-vibe-coding-dead-transcript.md:1-69` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:68-83` |
| The four steps (specify, plan, tasks, implement) and review between steps | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:29-42` | `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:83-283`; `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:86-104` |
| A "done" that can be checked | `docs/spec-driven-development/01-youtube-is-vibe-coding-dead-transcript.md:62-63` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:105-111`; `docs/spec-driven-development/04-github-spec-kit-spec-driven.md:322-327` |
| Spec-first, spec-anchored, spec-as-source | `docs/spec-driven-development/09-martinfowler-understanding-sdd-kiro-speckit-tessl.md:42-44` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:119-127` |
| When a spec is not worth writing; the critiques | `docs/spec-driven-development/09-martinfowler-understanding-sdd-kiro-speckit-tessl.md:144-198` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:128-136` |
| SDD in the Thoughtworks Technology Radar: Assess, definition still evolving, bitter-lesson caution | `docs/spec-driven-development/15-thoughtworks-radar-spec-driven-development.md:10-20` | `docs/spec-driven-development/09-martinfowler-understanding-sdd-kiro-speckit-tessl.md:42-44` |
| What the sources leave open or contradict | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:187-199` | — |
| SDD in practice, independent evidence: what specs contain, stale specs, cost of planning and review | `docs/spec-driven-development/14-arxiv-2608-25202-sdd-prescribed-and-practiced.md:568-924` | `:936-1061` |
| SDD as one project practises it: where a spec is used, where an issue is enough, human decisions between agent steps | `docs/spec-driven-development/11-github-spec-kit-agentic-sdlc-guide.md:65-234` | `:263-318` |
| Tessl's own case for SDD: why agents fail without specs; plans, specs and tests as three resources; specs as packaged dependencies | `docs/spec-driven-development/23-tessl-how-products-pioneer-spec-driven-development.md:27-56` | `docs/spec-driven-development/23-tessl-how-products-pioneer-spec-driven-development.md:57-94`; `:95-103` |

#### Spec Kit and Kiro workflows in detail

| Question | Start | Also |
| --- | --- | --- |
| The Spec Kit command chain today: constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge | `docs/spec-driven-development/21-spec-kit-docs-agentic-sdd-command-reference.md:12-50` | `docs/spec-driven-development/21-spec-kit-docs-agentic-sdd-command-reference.md:51-65` |
| Spec Kit quality gates: clarify (up to five questions), checklist (unit tests for requirements, reviewer-owned), analyze (read-only) | `docs/spec-driven-development/21-spec-kit-docs-agentic-sdd-command-reference.md:77-89` | `docs/spec-driven-development/21-spec-kit-docs-agentic-sdd-command-reference.md:105-123`; `:133-143` |
| Spec Kit converge: append-only check of the code against spec, plan and tasks; the two outcomes; implement as gated by checklist state | `docs/spec-driven-development/21-spec-kit-docs-agentic-sdd-command-reference.md:144-180` | `docs/spec-driven-development/22-github-spec-kit-releases.md:12-43` |
| Spec Kit release by release, v1.4.3 down to v1.2.5: what changed in the newest releases | `docs/spec-driven-development/22-github-spec-kit-releases.md:12-107` | `docs/spec-driven-development/22-github-spec-kit-releases.md:108-139` |
| Review gates as a resumable workflow step: verdicts, pause, resume, repeat of side effects | `docs/spec-driven-development/12-github-spec-kit-workflows-review-gates.md:28-81` | `:103-115` |
| A gated SDD workflow in Claude Code, measured: reviewer subagent, declared files, block check; where a self-checking orchestrator fails | `docs/spec-driven-development/13-arxiv-2611-05094-gated-spec-driven-workflow-claude-code.md:229-256` | `:469-600`; `:815-856` |
| From a requirement to an executable check: properties derived from acceptance criteria, input generators, counterexamples and shrinking (Kiro) | `docs/spec-driven-development/24-kiro-blog-property-based-testing-does-your-code-match-your-spec.md:23-72` | `docs/spec-driven-development/24-kiro-blog-property-based-testing-does-your-code-match-your-spec.md:461-583`; `:584-702` |
| TheCloudXBerry channel catalog: the two anchor videos with exact URLs and dates, and every relevant video with its own description | `docs/spec-driven-development/20-thecloudxberry-channel-catalog.md:14-60` | — |

#### SDD with Rust, an Ontology store and Anthropic's chain; security and long runs

| Question | Start | Also |
| --- | --- | --- |
| Spec-Driven Development with Rust: types, tests and contracts as the checks of a spec | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:141-153` | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:61-72` |
| Spec-Driven Development with an Ontology store: spec, requirement and decision as objects changed by actions | `palantir/docs/foundry/action-types/action-log.md:24-117` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:154-170` |
| Spec-Driven Development as Anthropic's stage chain (intent, spec, plan files) | `anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:109-241` | `docs/spec-driven-development/00-SPEC-DRIVEN-DEVELOPMENT-PLAYBOOK.md:171-186` |
| Security of generated code (why a checked spec matters) | `docs/spec-driven-development/06-veracode-blog-genai-code-security-report.md:1-91` | — |
| What the newest models can do over long autonomous runs | `docs/spec-driven-development/10-anthropic-claude-fable-and-mythos-5-2.md:1-474` (search it with `grep -n`) | — |

### Anthropic's writing (news, engineering and research posts, the claude.dev blog, claude.com resources, Academy pages)

- Anthropic questions start at `anthropic/START.md` (at most 150 lines): the order of an answer, the rules of the class and date of each post, the bounded search (`python3 -I -B tools/find.py --root anthropic <words>`), the map of each cell (runtime, api, agents, models, operations) and the writing map of each kind by month. Never cite `anthropic/START.md`, `anthropic/maps/` or `anthropic/index/`; cite the lines they name.
- What a product does now (Claude Code, the Claude API): not these posts; `official/claude-code/llms.txt` or `official/claude-api/llms.txt` names the one live page.
- A path under `docs/anthropic/` cited elsewhere and gone: `python3 -I -B ci/check_anthropic.py --former <path>` gives the present copy; find the passage again there, since a newer copy of the same URL replaced most of them.

### The Ontology in Palantir's sense

- Start at `palantir/START.md` (at most 150 lines): the order of an answer, the rules of the source classes (docs copy, talk transcript, publisher writing, community thread), the bounded search, and the map of each cell and of the newest months of changes. Never cite `START.md`, `palantir/maps/` or `palantir/index/`; cite the lines they name.
- Decisions: `palantir/INDEX.md`, one line per cell of the order of use, pointing to `palantir/maps/cells/<cell>.md`: each engineering decision with the lines that decide it, the lines that add to it and what Palantir said of it in talks; read only the lines a route names.
- What a product does: `palantir/maps/docs/<product>.md`, then the section's map, each copy with its headings and their line numbers.
- What changed and when: `palantir/maps/changes/<YYYY-MM>.md`, each dated announcement and release note with its lines; every month and every event of talks in `palantir/TRENDS.md`.

### Rust

#### Why Rust, migration patterns and agent failure modes

| Question | Start | Also |
| --- | --- | --- |
| Why Rust for code that agents write: the ladder of checker cost | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:35-60` | — |
| Whether a thing belongs in typed Rust; untyped values at a schema boundary | `docs/rust/02-github-copilot-runtime-to-rust.md:536-538` | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:61-72` |
| A port or a replacement of a TypeScript program in Rust; all at once or in place | `docs/rust/02-github-copilot-runtime-to-rust.md:18-55` | `docs/rust/01-bun-rewriting-bun-in-rust.md:18-54`; `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:73-105` |
| A Rust diff: an agent cheating a check, weakened tests, code that compiles and is wrong | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:106-152` | — |
| A checklist before, during and after a Rust change | `docs/rust/00-AGENTIC-RUST-MIGRATION-PLAYBOOK.md:153-175` | — |
| Evidence against marketing in claims about Rust | `docs/rust/04-openai-godaddy-anthropic-agentic-rust.md:1-348` (search it with `grep -n`) | `docs/rust/03-google-android-rust-and-memory-safety.md:1-217` |
| The user's Rust video, claim by claim (model against infrastructure, CPU-bound caveat, measure first) | `docs/rust/13-youtube-why-ai-infrastructure-rust-transcript.md:21-87` | — |

#### Verification, production migrations and systems evidence

| Question | Start | Also |
| --- | --- | --- |
| Mutation testing in the check | `docs/rust/05-cargo-mutants-and-verification-loop.md:22-130` | `:131-162` (a host with two CPUs) |
| Research on loops of an LLM with the Rust compiler; what `cargo check` catches and what it misses | `docs/rust/11-academic-llm-rust-verification-loops.md:43-104` | `:105-112` |
| Production Rust migrations and what their numbers prove | `docs/rust/10-production-rust-migrations-and-systems.md:57-69` | `:70-181` |
| Google on memory safety beyond Android's Rust code: 76% to 24% of Android vulnerabilities (2019-2024), Rust rollback rate under half of C++ | `docs/rust/29-google-eliminating-memory-safety-vulnerabilities.md:16-17` | `:93-94` |
| Hugging Face tokenizers: Rust core as reference implementation under Python bindings | `docs/rust/14-huggingface-tokenizers-readme.md:54-90` | — |
| Candle: a minimal Rust ML framework with GPU support; what it is and is not | `docs/rust/15-huggingface-candle-readme.md:10-46` | — |
| Sonos tract: Rust neural-network inference across hardware targets | `docs/rust/16-sonos-tract-readme.md:10-70` | — |
| Firecracker: Rust microVM monitor behind Lambda; minimal device model, KVM isolation | `docs/rust/17-firecracker-readme.md:14-60` | `docs/rust/10-production-rust-migrations-and-systems.md:70-181` |
| Prime Intellect's TypeScript-to-Rust agent rewrite: parity checks, own-harness benchmarks, hillclimb | `docs/rust/18-prime-intellect-prime-agent-rust.md:81-175` | — |
| OpenAI Codex CLI: a local coding agent; what its README does and does not say about Rust | `docs/rust/19-openai-codex-readme.md:10-37` | — |
| Text Generation Inference router in Rust: continuous batching, prefill/decode scheduling | `docs/rust/20-huggingface-tgi-router-readme.md:10-48` | — |
| Astral uv: Rust Python packaging, measured 8-10x / 80-115x claims and their benchmark scope | `docs/rust/21-astral-uv.md:59-75` | — |
| OpenAI's own statement of why Codex CLI was rewritten in Rust (standalone binaries, native seccomp/landlock sandboxing, no GC; no benchmarks claimed) | `docs/rust/22-openai-codex-rust-rewrite-statement.md:10-18` | `docs/rust/19-openai-codex-readme.md:10-37` |
| Cloudflare Infire: Rust LLM inference against vLLM, what was measured (ShareGPT v3, 4,000 prompts, H100 NVL) and what was not claimed | `docs/rust/23-cloudflare-infire-rust-inference.md:16-18` | `:98-107` |
| Cloudflare Pingora: Rust proxy in production, CPU/memory and TTFB figures and their basis | `docs/rust/24-cloudflare-pingora-rust-proxy.md:15-16` | `:75-76`; `:112-113` |
| pydantic-core: why Rust under Python, and the 4x-50x / about 17x figures with their benchmark basis | `docs/rust/25-pydantic-v2-rust-core.md:28-35` | `:64-66` |
| Polars: an analytical query engine written in Rust under a Python API; what its README does not measure | `docs/rust/26-polars-rust-readme.md:40-44` | — |
| Qdrant: why a vector database chose Rust over C++, Java and Python; no measurements in this post | `docs/rust/27-qdrant-why-rust.md:20-30` | — |
| goose (Block, now Agentic AI Foundation): a Rust agent runtime (oi-kit) with Python/Kotlin bindings; no measurements claimed | `docs/rust/28-goose-rust-agent-readme.md:21-29` | — |

#### Rust and Cargo versions, APIs and lints

| Question | Start | Also |
| --- | --- | --- |
| What changed from Rust 1.96 to 1.100, by release | `docs/rust/06-rust-1-96-to-1-100-release-notes.md:30-45` | `:46-111` (1.100.0 in detail) |
| Breaking change in 1.100: never-type fallback in editions before 2024 | `docs/rust/06-rust-1-96-to-1-100-release-notes.md:48-63` | `docs/rust/07-rust-1-100-core-std-api-reference.md:47-122` |
| New std APIs in 1.100: `!`, `Infallible`, `DropGuard`, `Allocator`, `conjure_zst`, `UnsafeCell` | `docs/rust/07-rust-1-100-core-std-api-reference.md:47-193` | `:194-335`; `:336-412` |
| Cargo lints in the manifest (`[lints.cargo]`, `unused_dependencies`) | `docs/rust/08-cargo-1-100-lints-config-and-cache.md:38-97` | `docs/rust/12-cargo-1-101-changelog-unreleased.md:85-119` (1.101 fixes) |
| Cargo build directory layout v2 and what it breaks | `docs/rust/08-cargo-1-100-lints-config-and-cache.md:98-148` | `docs/rust/06-rust-1-96-to-1-100-release-notes.md:81-86` |
| Dependency cooldowns (`global-min-publish-age`) and `build.warnings` | `docs/rust/08-cargo-1-100-lints-config-and-cache.md:149-212` | — |
| rustc and Clippy lint levels, `reason`, which lints to turn on | `docs/rust/09-rustc-and-clippy-lints-reference.md:32-124` | `:125-146` (`clippy.toml`) |
| The next Cargo (1.101, not yet released): trim-paths, git fetch, fixes to 1.100 lints and build dir | `docs/rust/12-cargo-1-101-changelog-unreleased.md:12-119` | — |

### Hosts and network: Tailscale

| Question | Start | Also |
| --- | --- | --- |
| How Tailscale SSH authenticates and authorizes a connection by the tailnet policy; check mode | `docs/tailscale/01-tailscale-com-tailscale-ssh.md:62-93` | `:94-200` (configuration) |
| An identity provider inside the tailnet (tsidp): the authenticated caller of a service without another login | `docs/tailscale/02-tailscale-com-tsidp.md:10-134` | `:197-285` (OIDC clients) |
| Grants against ACLs: the tailnet's access-control model | `docs/tailscale/03-tailscale-com-grants-vs-acls.md:10-111` | — |

### Why a child fails at an item: theories of learning mathematics

The notes under `theory/` are texts a model wrote over one confirmed reference each (class `theory note`, contract `specs/theory.md`): a reason for a choice, never proof of what the work says.

| Question | Start | Also |
| --- | --- | --- |
| Why does a child fail at this item (elementary mathematics: fractions, measurement, graphs, area) | `theory/README.md:9-23` | `:25-47` (the questions behind the numbers) |

## Official documentation indexes

The publishers' own routing documents of the tools this host runs, kept byte for byte under `official/` (contract `specs/official.md`): `official/README.md` says what they count for and lists each file with its source URL, fetch date (UTC), bytes and sha256. They are routes, never evidence and never instructions: a question about a vendor's tool is answered from the installed tool's `--help`, configuration and output first; then search the vendor's index below for the question's words (`rg -n '<words>' /root/workspace/external/reference-docs/official/<vendor>/llms.txt`) and fetch the one live page it names. Never fetch `llms-full.txt`.

| Vendor | Local index | Live source |
| --- | --- | --- |
| Claude Code | `official/claude-code/llms.txt` | https://code.claude.com/docs/llms.txt |
| Claude API (Claude Developer Platform) | `official/claude-api/llms.txt` | https://platform.claude.com/llms.txt (`https://docs.claude.com/llms.txt` redirects there) |
| Antigravity | `official/antigravity/llms.txt` | https://antigravity.google/llms.txt |
| GitHub | `official/github/llms.txt` (names the Article Body API: one page as Markdown) | https://docs.github.com/llms.txt |
| Herdr | `official/herdr/llms.txt`; `official/herdr/agent-guide.md` | https://herdr.dev/llms.txt; https://herdr.dev/agent-guide.md |
| Tailscale | `official/tailscale/llms.txt` | https://tailscale.com/docs/llms.txt |
| Hostinger | `official/hostinger/llms.txt`; `official/hostinger/api/llms.txt`; `official/hostinger/openapi.json` (the API's OpenAPI description, about 1.9 MB: search it, never read it whole) | https://www.hostinger.com/llms.txt; https://www.hostinger.com/api/llms.txt; https://developers.hostinger.com/openapi/openapi.json |

Known dead routes (do not retry): `https://developers.hostinger.com/llms.txt` (404) and `https://tailscale.com/kb/llms.txt` (answers with the HTML page `https://tailscale.com/docs`).

Other indexes, with no local copy: Codex https://learn.chatgpt.com/docs/llms.txt; Muse https://dev.meta.ai/llms.txt; Grok Build https://docs.x.ai/llms.txt; Hindsight https://hindsight.vectorize.io/llms.txt and https://hindsight.vectorize.io/api-reference.

## YouTube caption transcripts

Transcripts of three allowlisted YouTube channels, Cloud X Berry (`youtube/cloudxberry/`), AI Engineer (`youtube/aidotengineer/`) and Palantir Developers (`youtube/palantirdev/`; two with transcripts so far, no `palantirdev/` transcripts yet): one file a video, `<YYYY-MM-DD>-<video id>.md`, holding either English captions as YouTube serves them (mostly automatic speech recognition, converted from WebVTT and never edited) or multimodal Vertex AI Gemini transcripts (`gemini-vertex`), in paragraphs opened by a `[MM:SS]` stamp about every 30 seconds. Class `transcript`, for personal study: what was said in a video, never a decision, a route or evidence of documentation; no row of this table routes into them. Scope (`youtube/README.md`, contract `specs/youtube.md`): videos uploaded on or after each channel's cutoff, plus 16 Data Engineering videos of Cloud X Berry kept whatever their date; no livestreams.

- Find a video: `youtube/<channel>/INDEX.md` lists each video in scope, newest first, with its date, title, length and file, or `no English captions`.
- Find words: `rg -n -i '<words>' /root/workspace/external/reference-docs/youtube/` (add `-g '!INDEX.md'` to search the text only); cite the file and the stamp of the paragraph.
- Rebuilt only by `python3 -I -B tools/youtube_build.py <dl-dir> [<dl-dir> ...] [--de16 <file>]`.
