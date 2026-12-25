Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Models: choice, capabilities, prompting, evals (`models`) (part 2 of 2)

Which Claude model to use and how: model choice, capabilities and limits of each model, prompting and effort, evaluations and benchmarks, and Anthropic research on how models behave (alignment, interpretability, safety evaluations).

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

Part 2 of 2, listed in anthropic/maps/cells/models.md; previous anthropic/maps/cells/models-01.md.

## `models.switch-compat`: What must change when a request moves to another current Claude model (thinking, tool_choice, history)?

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
- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § CHECK COMPATIBILITY BEFORE MIGRATING
  - conflict `api.forced-tool-choice`: as above
  - conflict `api.thinking-budget`: as above
  - conflict `models.preserved-thinking-scope`: as above
- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:124-130 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § MIGRATING FROM SONNET 5
- also: anthropic/writing/blog/which-claude-model-should-you-build-with.md:150-158 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Switch at a natural break
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:62-68 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § Building with Claude Sonnet 5.5

## `models.task-cost`: What does a task cost on a model, and which settings change the cost?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:96-106 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Capability and cost per finished task
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:32-44 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § THE COST OF A TASK, AND THE COST OF A RETRY
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:48-60 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § WHAT DOES A TASK COST?
- also: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:72-78 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Cache reads
- also: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:180-184 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Raise effort before you change models

## `models.which-model`: Which Claude model should an application or session start on (Fable, Opus, Sonnet or Haiku), and when should it move up or down?

- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-6.md:445-454 · Anthropic writing: claude.dev blog post, published 2026-12-21, copied 2026-12-25 · § COMPARE OPUS 5.6 WITH FABLE 5.2
- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:40-54 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § TL;DR
- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:56-70 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § PICK A MODEL BY TASK
- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:24-28 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05 · § Claude Fable 5.2 and Mythos 5.2
- also: anthropic/writing/blog/which-claude-model-should-you-build-with.md:218-227 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § MEASURE ON YOUR OWN WORK
- also: anthropic/writing/resources/articles/claude-models-explained-choosing-the-best-model-for-your-use-case.md:52-66 · Anthropic writing: resource article, published 2026-07-24, copied 2026-12-05 · § How to choose which Claude model is best for your workload

## Conflict `models.fable-data-retention`: Whether Fable models can be used with zero data retention.

- Fable requires 30-day retention of customer data · anthropic/writing/news/fable-mythos-access.md:16-23 · 2026-06-12 · Anthropic writing: news, published 2026-06-12, copied 2026-12-05
- eligible customers can use Fable 5.2 and Mythos 5.2 with ZDR (Enterprise Frontier Safeguards); others have 30-day retention · anthropic/writing/news/claude-fable-and-mythos-5-2.md:353-357 · 2026-11-09 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
- current: ZDR for eligible enterprise customers via Enterprise Frontier Safeguards (private beta); 30-day retention for other customers. Why: The Fable 5.2 launch post (2026-11-09) is later than the June statement on Fable 5.

## Conflict `models.preserved-thinking-scope`: Which API accounts preserved thinking (the anti-distillation rule on edited prior context) applies to.

- Fable 5.1 and Opus 5.5, API accounts created on or after August 31, 2026 · anthropic/writing/news/claude-opus-5-5.md:428-432 · 2026-09-22 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05
- now applies to all accounts · anthropic/writing/news/claude-fable-and-mythos-5-2.md:349-351 · 2026-11-09 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
- Fable 5.2 extends preserved thinking to every API account · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-209 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: All API accounts. Why: The Fable 5.2 launch post and model guide (2026-11-09) expand the rollout announced with Opus 5.5 (2026-09-22).

## Conflict `models.sonnet-5-5-cache-read-price`: The price of a Sonnet 5.5 cache read per million tokens.

- $0.20 per million, same as Sonnet 5 · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:87-97 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
- $0.10 per million, cut by 50% from $0.20 · anthropic/writing/news/claude-haiku-5-5.md:163-167 · 2026-10-07 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05
- $0.10 per million · anthropic/writing/blog/which-claude-model-should-you-build-with.md:72-85 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
- current: $0.10 per million tokens. Why: The Haiku 5.5 launch post (2026-10-07) announces the cut from $0.20 to $0.10, and the later model guide (2026-11-09) lists $0.10; the Sonnet 5.5 launch post copy already shows $0.10, so it appears edited after the cut.

## Conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.

- Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
- to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
- remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
- asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
- current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
