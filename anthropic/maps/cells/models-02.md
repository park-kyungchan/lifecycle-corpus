Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Models: choice, capabilities, prompting, evals (`models`) (part 2 of 2)

Which Claude model to use and how: model choice, capabilities and limits of each model, prompting and effort, evaluations and benchmarks, and Anthropic research on how models behave (alignment, interpretability, safety evaluations).

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

Part 2 of 2, listed in anthropic/maps/cells/models.md; previous anthropic/maps/cells/models-01.md.

## `models.which-model`: Which Claude model should an application or session start on (Fable, Opus, Sonnet or Haiku), and when should it move up or down?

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
