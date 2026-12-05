Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# API: the Claude API from a program (`api`)

How a program calls Claude: the Messages API, tool use and tool definitions, prompt caching, context windows, context editing and compaction, batch processing, files, streaming, token counting and the SDKs.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

## `api.advanced-tool-use`: When should tool search, programmatic tool calling or tool use examples be used?

- decides: anthropic/writing/engineering/advanced-tool-use.md:121-136 · Anthropic writing: engineering post, published 2025-11-24, copied 2026-12-05 · § When to use the Tool Search Tool
- decides: anthropic/writing/engineering/advanced-tool-use.md:447-461 · Anthropic writing: engineering post, published 2025-11-24, copied 2026-12-05 · § Best practices
- also: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:87-93 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § Use tool search to defer instead of remove
- also: anthropic/writing/engineering/advanced-tool-use.md:307-323 · Anthropic writing: engineering post, published 2025-11-24, copied 2026-12-05 · § When to use Programmatic Tool Calling

## `api.advisor-strategy`: Should a cheaper executor model consult a stronger advisor model (the advisor tool), and how do I tell if it pays off?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:191-197 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Escalate hard decisions to an advisor
  - conflict `api.advisor-value`: Whether pairing a cheaper executor with a stronger advisor model beats the executor alone for the cost.
    - Sonnet with an Opus advisor gained 2.7 points on SWE-bench Multilingual and cut cost per task 11.9% · anthropic/writing/resources/articles/the-advisor-strategy.md:18-26 · 2026-04-09 · Anthropic writing: resource article, published 2026-04-09, copied 2026-12-05
    - Of four advisor pairings in the cost guide, none clearly beat its executor alone; measure consult rate first · anthropic/writing/blog/which-claude-model-should-you-build-with.md:191-197 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: Treat the advisor as unproven for your workload: measure the executor consult rate and evaluate against the executor alone before adopting. Why: The 2026-11-09 post is later and reports the platform cost guide results on current models, which are more cautious than the launch post.
- decides: anthropic/writing/resources/articles/the-advisor-strategy.md:81-89 · Anthropic writing: resource article, published 2026-04-09, copied 2026-12-05 · § Get started
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:208-210 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § 5. Check your advisor pairing
- also: anthropic/writing/resources/articles/the-advisor-strategy.md:18-26 · Anthropic writing: resource article, published 2026-04-09, copied 2026-12-05 · § Build cost-effective agents with the advisor strategy
  - conflict `api.advisor-value`: as above

## `api.batch`: When should requests go through the Message Batches API instead of synchronous calls?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:144-150 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Getting started
- decides: anthropic/writing/resources/articles/message-batches-api.md:23-32 · Anthropic writing: resource article, published 2024-10-08, copied 2026-12-05 · § High throughput at half the cost
- also: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:133-138 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Automating cost reduction
- also: anthropic/writing/resources/articles/message-batches-api.md:34-36 · Anthropic writing: resource article, published 2024-10-08, copied 2026-12-05 · § Pricing

## `api.cache-ttl`: When should a prompt cache use the 1-hour TTL instead of the default 5 minutes?

- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:250-254 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § How the cache works
- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:50-53 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § How to fix it
- also: anthropic/writing/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context.md:48-54 · Anthropic writing: resource article, published 2026-09-24, copied 2026-12-05 · § Claude Code is better at using the cache
- also: anthropic/writing/resources/articles/agent-capabilities-api.md:65-69 · Anthropic writing: resource article, published 2025-05-22, copied 2026-12-05 · § Extended prompt caching

## `api.citations`: How should answers grounded in documents cite their sources (Citations)?

- decides: anthropic/writing/resources/articles/introducing-citations-api.md:20-26 · Anthropic writing: resource article, published 2025-06-23, copied 2026-12-05 · § Trust by verification
- decides: anthropic/writing/resources/articles/introducing-citations-api.md:36-42 · Anthropic writing: resource article, published 2025-06-23, copied 2026-12-05 · § How it works
- also: anthropic/writing/resources/articles/introducing-citations-api.md:44-46 · Anthropic writing: resource article, published 2025-06-23, copied 2026-12-05 · § Pricing
- also: anthropic/writing/resources/articles/web-search-api.md:39-49 · Anthropic writing: resource article, published 2025-05-07, copied 2026-12-05 · § Build with trust and control

## `api.claude-api-skill`: How should a coding agent learn the current Claude API and migrate or audit API code (the claude-api skill)?

- decides: anthropic/writing/resources/articles/claude-api-skill.md:14-25 · Anthropic writing: resource article, published 2026-04-29, copied 2026-12-05 · § Building with the Claude API skill
- decides: anthropic/writing/resources/articles/claude-api-skill.md:69-71 · Anthropic writing: resource article, published 2026-04-29, copied 2026-12-05 · § For Claude-powered coding agents
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:124-130 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § MIGRATING FROM SONNET 5
- also: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:144-150 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Getting started

## `api.code-execution-tool`: When should the code execution tool or the MCP connector on the API be used?

- decides: anthropic/writing/resources/articles/improved-web-search-with-dynamic-filtering.md:78-86 · Anthropic writing: resource article, published 2026-02-17, copied 2026-12-05 · § Code execution, memory, and more tools are now generally available
- decides: anthropic/writing/resources/articles/agent-capabilities-api.md:24-38 · Anthropic writing: resource article, published 2025-05-22, copied 2026-12-05 · § Code execution tool
- decides: anthropic/writing/resources/articles/agent-capabilities-api.md:40-55 · Anthropic writing: resource article, published 2025-05-22, copied 2026-12-05 · § MCP connector
- also: anthropic/writing/resources/articles/agent-capabilities-api.md:38-38 · Anthropic writing: resource article, published 2025-05-22, copied 2026-12-05 · § Code execution tool

## `api.compaction`: How should a long conversation be compacted without losing the prompt cache?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:50-51 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § How to fix it
- decides: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:101-113 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § COMPACTING WITHOUT BREAKING THE CACHE
- also: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:285-289 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Compaction, /compact and /clear
- also: anthropic/writing/news/claude-opus-4-6.md:248-252 · Anthropic writing: news, published 2026-02-05, copied 2026-12-05 · § Product and API updates

## `api.console-prompt-tools`: Which tools help write, audit and evaluate prompts (Console generator, improver, Evaluate; /claude-api prompt-audit)?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:66-68 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § How to fix it
- decides: anthropic/writing/resources/articles/upgraded-anthropic-console.md:16-34 · Anthropic writing: resource article, published 2025-03-06, copied 2026-12-05 · § Build reliable AI applications
- decides: anthropic/writing/resources/articles/evaluate-prompts.md:28-40 · Anthropic writing: resource article, published 2024-07-09, copied 2026-12-05 · § Generate a test suite
- also: anthropic/writing/resources/articles/prompt-improver.md:18-32 · Anthropic writing: resource article, published 2024-10-14, copied 2026-12-05 · § Better prompts for better completions
- also: anthropic/writing/resources/articles/prompt-generator.md:10-18 · Anthropic writing: resource article, published 2024-05-20, copied 2026-12-05 · § Generate better prompts in the developer console

## `api.context-editing-memory`: How should context editing and the memory tool keep a long agent within its context window?

- decides: anthropic/writing/resources/articles/context-management.md:18-26 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Context windows have limits, but real work doesn’t
- decides: anthropic/writing/resources/articles/context-management.md:26-37 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Context windows have limits, but real work doesn’t
- also: anthropic/writing/resources/articles/improved-web-search-with-dynamic-filtering.md:78-86 · Anthropic writing: resource article, published 2026-02-17, copied 2026-12-05 · § Code execution, memory, and more tools are now generally available
- also: anthropic/writing/resources/articles/context-management.md:47-51 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Performance improvements with context management

## `api.extended-thinking`: Should thinking be on, and is its depth set by a token budget or by adaptive thinking and effort on current models?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-213 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § CHECK COMPATIBILITY BEFORE MIGRATING
  - conflict `api.forced-tool-choice`: Whether a request can force Claude to call a tool with tool_choice of type any or tool.
    - Forced tool use is supported: developers can specify which tools Claude should use · anthropic/writing/resources/articles/tool-use-ga.md:28-33 · 2024-05-30 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05
    - On Sonnet 5.5, tool_choice any or tool returns a 400 error; send auto with strict tools · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-170 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - tool_choice any or tool returns a 400 error on Sonnet 5.5, Opus 5.5 and Fable 5.2 · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it. Why: The 2026 posts are the later dated posts and name the current models; the 2024 post describes the Claude 3 family.
  - conflict `api.thinking-budget`: How a request sets how much Claude thinks: a fixed thinking token budget or adaptive thinking with an effort level.
    - Set a thinking budget of up to N tokens (up to 128K) via the API · anthropic/writing/news/claude-3-7-sonnet.md:26-28 · 2025-02-24 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05
    - A fixed thinking budget is not supported on Opus 4.7; it uses adaptive thinking · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-52 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - Replace budget_tokens with an effort level; Opus 5.5 and Fable 5.2 always think · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-213 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: Adaptive thinking controlled by an effort level; manual budget_tokens is retired on current models. Why: The later dated posts (2026-04-16, 2026-11-09) describe the current models and say fixed budgets are unsupported or to be replaced by effort.
  - conflict `models.preserved-thinking-scope`: Which API accounts preserved thinking (the anti-distillation rule on edited prior context) applies to.
    - Fable 5.1 and Opus 5.5, API accounts created on or after August 31, 2026 · anthropic/writing/news/claude-opus-5-5.md:428-432 · 2026-09-22 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05
    - now applies to all accounts · anthropic/writing/news/claude-fable-and-mythos-5-2.md:349-351 · 2026-11-09 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
    - Fable 5.2 extends preserved thinking to every API account · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-209 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: All API accounts. Why: The Fable 5.2 launch post and model guide (2026-11-09) expand the rollout announced with Opus 5.5 (2026-09-22).
- decides: anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-52 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05 · § Working with adaptive thinking
  - conflict `api.thinking-budget`: as above
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
- also: anthropic/writing/news/claude-opus-4-6.md:248-251 · Anthropic writing: news, published 2026-02-05, copied 2026-12-05 · § Product and API updates
- also: anthropic/writing/news/claude-3-7-sonnet.md:26-28 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05 · § Claude 3.7 Sonnet: Frontier reasoning made practical
  - conflict `api.thinking-budget`: as above

## `api.files-skills-computer-use`: When should the Files API, the Skills API and computer use be used in a production agent?

- decides: anthropic/writing/resources/articles/computer-use-skills-api-files-api.md:14-20 · Anthropic writing: resource article, published 2026-08-20, copied 2026-12-05 · § Building agents on the Claude Platform
- decides: anthropic/writing/resources/articles/computer-use-skills-api-files-api.md:22-27 · Anthropic writing: resource article, published 2026-08-20, copied 2026-12-05 · § What's new with general availability
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:204-206 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § 4. Move computer use to the toolset
- also: anthropic/writing/resources/articles/agent-capabilities-api.md:57-63 · Anthropic writing: resource article, published 2025-05-22, copied 2026-12-05 · § Files API

## `api.long-context`: When is the 1M token context window worth its cost, and which models have it?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:130-142 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Context against cost
  - conflict `api.long-context-premium`: Whether prompts over 200K tokens in the 1M context window cost a long-context premium and need a beta.
    - Public beta; prompts over 200K cost $6/$22.50 per MTok instead of $3/$15 (Sonnet 4) · anthropic/writing/resources/articles/1m-context.md:16-39 · 2025-08-12 · Anthropic writing: resource article, published 2025-08-12, copied 2026-12-05
    - GA with no long-context premium and no beta header for Opus 4.6 and Sonnet 4.6 · anthropic/writing/resources/articles/1m-context-ga.md:10-23 · 2026-03-13 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05
    - Every current model has 1M context; only Haiku 5.5 prices by prompt length (over 100K at five times) · anthropic/writing/blog/which-claude-model-should-you-build-with.md:130-140 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: No long-context premium on current models except Haiku 5.5, whose price rises for prompts over 100K tokens; no beta header needed. Why: The 2026 posts are later and state the pricing that replaced the 2025 Sonnet 4 beta premium.
- decides: anthropic/writing/resources/articles/1m-context-ga.md:27-35 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05 · § Long context that holds up
- also: anthropic/writing/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context.md:20-32 · Anthropic writing: resource article, published 2026-09-24, copied 2026-12-05 · § Claude Code trends
- also: anthropic/writing/resources/articles/1m-context-ga.md:16-23 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05 · § 1M context is now generally available for Opus 4.6 and Sonnet 4.6
  - conflict `api.long-context-premium`: as above

## `api.message-threads`: When should message threads be used to make long-running agents faster?

- decides: anthropic/writing/resources/articles/message-threads.md:16-22 · Anthropic writing: resource article, published 2026-11-02, copied 2026-12-05 · § How message threads works
- decides: anthropic/writing/resources/articles/message-threads.md:22-30 · Anthropic writing: resource article, published 2026-11-02, copied 2026-12-05 · § How message threads works
- also: anthropic/writing/resources/articles/message-threads.md:32-34 · Anthropic writing: resource article, published 2026-11-02, copied 2026-12-05 · § Getting started

## `api.platform-reliability`: How should Claude be used to migrate or harden a live service safely (production as verifier, a chaos loop on staging)?

- decides: anthropic/writing/engineering/migrating-api-to-rust.md:186-194 · Anthropic writing: engineering post, published 2026-11-25, copied 2026-12-05 · § Lessons learned
- decides: anthropic/writing/blog/chaos-loop-claude-docs-launch.md:143-164 · Anthropic writing: claude.dev blog post, published 2026-11-17, copied 2026-12-05 · § TRYING THIS OUT
- also: anthropic/writing/engineering/migrating-api-to-rust.md:18-20 · Anthropic writing: engineering post, published 2026-11-25, copied 2026-12-05 · § Migrating our Messages API to Rust
- also: anthropic/writing/blog/chaos-loop-claude-docs-launch.md:32-41 · Anthropic writing: claude.dev blog post, published 2026-11-17, copied 2026-12-05 · § Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

## `api.prompt-caching`: How should prompt caching be used: what to cache, where breakpoints go, what it saves?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:20-53 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Prompt cache
- decides: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:46-57 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § LAY OUT YOUR PROMPT FOR CACHING
- also: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:115-125 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § LESSONS LEARNED
- also: anthropic/writing/resources/articles/prompt-caching.md:40-42 · Anthropic writing: resource article, published 2025-08-14, copied 2026-12-05 · § How we price cached prompts

## `api.retrieval`: How should retrieval (RAG) over a knowledge base be built: contextual retrieval or the whole corpus in the prompt?

- decides: anthropic/writing/engineering/contextual-retrieval.md:22-28 · Anthropic writing: engineering post, published 2024-09-19, copied 2026-12-05 · § A note on simply using a longer prompt
- decides: anthropic/writing/engineering/contextual-retrieval.md:171-182 · Anthropic writing: engineering post, published 2024-09-19, copied 2026-12-05 · § Conclusion
- also: anthropic/writing/resources/articles/1m-context-ga.md:27-35 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05 · § Long context that holds up
- also: anthropic/writing/engineering/contextual-retrieval.md:71-73 · Anthropic writing: engineering post, published 2024-09-19, copied 2026-12-05 · § Introducing Contextual Retrieval

## `api.structured-outputs`: How should a program get output that always matches a JSON schema?

- decides: anthropic/writing/resources/articles/structured-outputs-on-the-claude-developer-platform.md:12-20 · Anthropic writing: resource article, published 2025-11-14, copied 2026-12-05 · § Structured outputs on the Claude Developer Platform
- decides: anthropic/writing/resources/articles/structured-outputs-on-the-claude-developer-platform.md:22-32 · Anthropic writing: resource article, published 2025-11-14, copied 2026-12-05 · § Building reliable applications
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-198 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § 2. Replace forced tool_choice with auto plus strict tools
  - conflict `api.forced-tool-choice`: Whether a request can force Claude to call a tool with tool_choice of type any or tool.
    - Forced tool use is supported: developers can specify which tools Claude should use · anthropic/writing/resources/articles/tool-use-ga.md:28-33 · 2024-05-30 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05
    - On Sonnet 5.5, tool_choice any or tool returns a 400 error; send auto with strict tools · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-170 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - tool_choice any or tool returns a 400 error on Sonnet 5.5, Opus 5.5 and Fable 5.2 · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it. Why: The 2026 posts are the later dated posts and name the current models; the 2024 post describes the Claude 3 family.

## `api.think-tool`: Should an agent get a "think" tool, or rely on extended thinking instead?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:55-61 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Instructions
- decides: anthropic/writing/engineering/claude-think-tool.md:12-16 · Anthropic writing: engineering post, published 2025-03-20, copied 2026-12-05 · § **The "think" tool:** Enabling Claude to stop and think in complex tool use situations
- also: anthropic/writing/engineering/claude-think-tool.md:288-294 · Anthropic writing: engineering post, published 2025-03-20, copied 2026-12-05 · § When to use the "think" tool

## `api.token-efficiency`: Which API features and audits cut token use and cost (cache-aware limits, token-efficient tools, cost-optimize)?

- decides: anthropic/writing/resources/articles/reducing-cost-and-improving-performance-with-claude-platform.md:125-131 · Anthropic writing: resource article, published 2026-09-08, copied 2026-12-05 · § Automating cost reduction
- decides: anthropic/writing/resources/articles/token-saving-updates.md:22-34 · Anthropic writing: resource article, published 2025-03-13, copied 2026-12-05 · § Cache-aware rate limits
- also: anthropic/writing/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context.md:38-44 · Anthropic writing: resource article, published 2026-09-24, copied 2026-12-05 · § Cache is cheap
- also: anthropic/writing/resources/articles/token-saving-updates.md:46-52 · Anthropic writing: resource article, published 2025-03-13, copied 2026-12-05 · § Token-efficient tool use

## `api.tool-use`: How does a program give Claude tools, and can it still force a tool with tool_choice?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § CHECK COMPATIBILITY BEFORE MIGRATING
  - conflict `api.forced-tool-choice`: Whether a request can force Claude to call a tool with tool_choice of type any or tool.
    - Forced tool use is supported: developers can specify which tools Claude should use · anthropic/writing/resources/articles/tool-use-ga.md:28-33 · 2024-05-30 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05
    - On Sonnet 5.5, tool_choice any or tool returns a 400 error; send auto with strict tools · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-170 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - tool_choice any or tool returns a 400 error on Sonnet 5.5, Opus 5.5 and Fable 5.2 · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it. Why: The 2026 posts are the later dated posts and name the current models; the 2024 post describes the Claude 3 family.
  - conflict `api.thinking-budget`: How a request sets how much Claude thinks: a fixed thinking token budget or adaptive thinking with an effort level.
    - Set a thinking budget of up to N tokens (up to 128K) via the API · anthropic/writing/news/claude-3-7-sonnet.md:26-28 · 2025-02-24 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05
    - A fixed thinking budget is not supported on Opus 4.7; it uses adaptive thinking · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-52 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - Replace budget_tokens with an effort level; Opus 5.5 and Fable 5.2 always think · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-213 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: Adaptive thinking controlled by an effort level; manual budget_tokens is retired on current models. Why: The later dated posts (2026-04-16, 2026-11-09) describe the current models and say fixed budgets are unsupported or to be replaced by effort.
  - conflict `models.preserved-thinking-scope`: Which API accounts preserved thinking (the anti-distillation rule on edited prior context) applies to.
    - Fable 5.1 and Opus 5.5, API accounts created on or after August 31, 2026 · anthropic/writing/news/claude-opus-5-5.md:428-432 · 2026-09-22 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05
    - now applies to all accounts · anthropic/writing/news/claude-fable-and-mythos-5-2.md:349-351 · 2026-11-09 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
    - Fable 5.2 extends preserved thinking to every API account · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-209 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: All API accounts. Why: The Fable 5.2 launch post and model guide (2026-11-09) expand the rollout announced with Opus 5.5 (2026-09-22).
- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-198 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § 2. Replace forced tool_choice with auto plus strict tools
  - conflict `api.forced-tool-choice`: as above
- also: anthropic/writing/resources/articles/tool-use-ga.md:16-33 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05 · § Tool use
  - conflict `api.forced-tool-choice`: as above

## `api.web-search`: When should the web search tool be used, and what does dynamic filtering add?

- decides: anthropic/writing/resources/articles/improved-web-search-with-dynamic-filtering.md:16-22 · Anthropic writing: resource article, published 2026-02-17, copied 2026-12-05 · § Web search with dynamic filtering
- decides: anthropic/writing/resources/articles/improved-web-search-with-dynamic-filtering.md:49-51 · Anthropic writing: resource article, published 2026-02-17, copied 2026-12-05 · § Dynamic filtering in the web search and fetch tools
- also: anthropic/writing/resources/articles/improved-web-search-with-dynamic-filtering.md:39-43 · Anthropic writing: resource article, published 2026-02-17, copied 2026-12-05 · § **Evaluating Claude’s ability to search the web**‍
- also: anthropic/writing/resources/articles/web-search-api.md:39-49 · Anthropic writing: resource article, published 2025-05-07, copied 2026-12-05 · § Build with trust and control

## `api.workspaces-keys`: How should API keys, workspaces and limits be separated per project?

- decides: anthropic/writing/resources/articles/workspaces.md:14-20 · Anthropic writing: resource article, published 2024-09-10, copied 2026-12-05 · § Workspaces in the Anthropic API Console
- decides: anthropic/writing/resources/articles/workspaces.md:22-28 · Anthropic writing: resource article, published 2024-09-10, copied 2026-12-05 · § Managing multiple deployments
- also: anthropic/writing/resources/articles/workspaces.md:30-32 · Anthropic writing: resource article, published 2024-09-10, copied 2026-12-05 · § Getting started

## Conflict `api.advisor-value`: Whether pairing a cheaper executor with a stronger advisor model beats the executor alone for the cost.

- Sonnet with an Opus advisor gained 2.7 points on SWE-bench Multilingual and cut cost per task 11.9% · anthropic/writing/resources/articles/the-advisor-strategy.md:18-26 · 2026-04-09 · Anthropic writing: resource article, published 2026-04-09, copied 2026-12-05
- Of four advisor pairings in the cost guide, none clearly beat its executor alone; measure consult rate first · anthropic/writing/blog/which-claude-model-should-you-build-with.md:191-197 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: Treat the advisor as unproven for your workload: measure the executor consult rate and evaluate against the executor alone before adopting. Why: The 2026-11-09 post is later and reports the platform cost guide results on current models, which are more cautious than the launch post.

## Conflict `api.forced-tool-choice`: Whether a request can force Claude to call a tool with tool_choice of type any or tool.

- Forced tool use is supported: developers can specify which tools Claude should use · anthropic/writing/resources/articles/tool-use-ga.md:28-33 · 2024-05-30 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05
- On Sonnet 5.5, tool_choice any or tool returns a 400 error; send auto with strict tools · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-170 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
- tool_choice any or tool returns a 400 error on Sonnet 5.5, Opus 5.5 and Fable 5.2 · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it. Why: The 2026 posts are the later dated posts and name the current models; the 2024 post describes the Claude 3 family.

## Conflict `api.long-context-premium`: Whether prompts over 200K tokens in the 1M context window cost a long-context premium and need a beta.

- Public beta; prompts over 200K cost $6/$22.50 per MTok instead of $3/$15 (Sonnet 4) · anthropic/writing/resources/articles/1m-context.md:16-39 · 2025-08-12 · Anthropic writing: resource article, published 2025-08-12, copied 2026-12-05
- GA with no long-context premium and no beta header for Opus 4.6 and Sonnet 4.6 · anthropic/writing/resources/articles/1m-context-ga.md:10-23 · 2026-03-13 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05
- Every current model has 1M context; only Haiku 5.5 prices by prompt length (over 100K at five times) · anthropic/writing/blog/which-claude-model-should-you-build-with.md:130-140 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: No long-context premium on current models except Haiku 5.5, whose price rises for prompts over 100K tokens; no beta header needed. Why: The 2026 posts are later and state the pricing that replaced the 2025 Sonnet 4 beta premium.

## Conflict `api.thinking-budget`: How a request sets how much Claude thinks: a fixed thinking token budget or adaptive thinking with an effort level.

- Set a thinking budget of up to N tokens (up to 128K) via the API · anthropic/writing/news/claude-3-7-sonnet.md:26-28 · 2025-02-24 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05
- A fixed thinking budget is not supported on Opus 4.7; it uses adaptive thinking · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-52 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
- Replace budget_tokens with an effort level; Opus 5.5 and Fable 5.2 always think · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-213 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: Adaptive thinking controlled by an effort level; manual budget_tokens is retired on current models. Why: The later dated posts (2026-04-16, 2026-11-09) describe the current models and say fixed budgets are unsupported or to be replaced by effort.
