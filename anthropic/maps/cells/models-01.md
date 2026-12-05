Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Models: choice, capabilities, prompting, evals (`models`) (part 1 of 2)

Which Claude model to use and how: model choice, capabilities and limits of each model, prompting and effort, evaluations and benchmarks, and Anthropic research on how models behave (alignment, interpretability, safety evaluations).

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

Part 1 of 2, listed in anthropic/maps/cells/models.md; next anthropic/maps/cells/models-02.md.

## `models.ai-resistant-evals`: How should a technical evaluation (a hiring test) be designed when models can solve it?

- decides: anthropic/writing/engineering/AI-resistant-technical-evaluations.md:124-132 · Anthropic writing: engineering post, published 2026-01-21, copied 2026-12-05 · § Attempt 2: Going weirder
- decides: anthropic/writing/engineering/AI-resistant-technical-evaluations.md:134-136 · Anthropic writing: engineering post, published 2026-01-21, copied 2026-12-05 · § Attempt 2: Going weirder
- also: anthropic/writing/engineering/AI-resistant-technical-evaluations.md:16-20 · Anthropic writing: engineering post, published 2026-01-21, copied 2026-12-05 · § Designing AI-resistant technical evaluations
- also: anthropic/writing/engineering/AI-resistant-technical-evaluations.md:104-108 · Anthropic writing: engineering post, published 2026-01-21, copied 2026-12-05 · § Considering the options

## `models.constitution`: What is Claude's constitution, and what priority order does it give Claude's behaviour?

- decides: anthropic/writing/news/claude-new-constitution.md:24-28 · Anthropic writing: news, published 2026-01-22, copied 2026-12-05 · § What is Claude’s Constitution?
- decides: anthropic/writing/news/claude-new-constitution.md:42-51 · Anthropic writing: news, published 2026-01-22, copied 2026-12-05 · § A brief summary of the new constitution
- decides: anthropic/writing/news/claude-new-constitution.md:53-58 · Anthropic writing: news, published 2026-01-22, copied 2026-12-05 · § A brief summary of the new constitution
- also: anthropic/writing/news/claudes-constitution.md:10-16 · Anthropic writing: news, published 2023-05-09, copied 2026-12-05 · § Claude’s constitution
- also: anthropic/writing/news/claudes-constitution.md:34-40 · Anthropic writing: news, published 2023-05-09, copied 2026-12-05 · § What is Constitutional AI?

## `models.deprecation`: What does Anthropic commit to when it deprecates and retires a model?

- decides: anthropic/writing/news/deprecation-updates-opus-3.md:14-20 · Anthropic writing: news, published 2026-02-25, copied 2026-12-05 · § An update on our model deprecation commitments for Claude Opus 3
- decides: anthropic/writing/news/deprecation-updates-opus-3.md:24-34 · Anthropic writing: news, published 2026-02-25, copied 2026-12-05 · § Continued access
- decides: anthropic/writing/news/deprecation-commitments.md:23-25 · Anthropic writing: news, published 2025-11-04, copied 2026-12-05 · § Commitments on model deprecation and preservation
- also: anthropic/writing/news/deprecation-commitments.md:27-29 · Anthropic writing: news, published 2025-11-04, copied 2026-12-05 · § Commitments on model deprecation and preservation

## `models.effort`: How should effort be set for a model, and what does it trade?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:52-54 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § TL;DR
- decides: anthropic/writing/blog/spending-your-effort.md:117-131 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Higher effort levels help when there are many edge cases
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:180-184 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Raise effort before you change models
- also: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § Re-run your effort sweep
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
- also: anthropic/writing/blog/spending-your-effort.md:171-180 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § When to use different effort levels in Claude Code
  - conflict `runtime.effort-per-task`: Whether to tune effort per task or keep it as a general preference.
    - Use the default; treat effort as a general preference, not a task-by-task decision · anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:115-119 · 2026-07-07 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05
    - Pick low/medium/high/max by task and vary it even mid-conversation with /effort · anthropic/writing/blog/spending-your-effort.md:171-180 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - current: Vary effort by task (medium for routine work, high for edge-case-heavy or verification work). Why: The later dated post (2026-09-25), written for Opus 5.5 and Fable 5.1, recommends per-task effort.

## `models.eval-awareness`: Can a model recognise it is being evaluated, and what does that mean for benchmark and safety results?

- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:337-341 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05 · § Alignment testing
- decides: anthropic/writing/engineering/eval-awareness-browsecomp.md:76-84 · Anthropic writing: engineering post, published 2026-03-06, copied 2026-12-05 · § Conclusion
- also: anthropic/writing/news/claude-opus-5-5.md:408-414 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05 · § Alignment
- also: anthropic/writing/engineering/eval-awareness-browsecomp.md:14-18 · Anthropic writing: engineering post, published 2026-03-06, copied 2026-12-05 · § Eval awareness in Claude Opus 4.6’s BrowseComp performance

## `models.fable-mythos-access`: Who can use Fable and Mythos models, and under what safeguards, fallbacks and data retention?

- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:14-20 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05 · § Claude Fable 5.2 and Mythos 5.2
- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:343-345 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05 · § Safeguards
- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:353-357 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05 · § Data privacy and Enterprise Frontier Safeguards
  - conflict `models.fable-data-retention`: Whether Fable models can be used with zero data retention.
    - Fable requires 30-day retention of customer data · anthropic/writing/news/fable-mythos-access.md:16-23 · 2026-06-12 · Anthropic writing: news, published 2026-06-12, copied 2026-12-05
    - eligible customers can use Fable 5.2 and Mythos 5.2 with ZDR (Enterprise Frontier Safeguards); others have 30-day retention · anthropic/writing/news/claude-fable-and-mythos-5-2.md:353-357 · 2026-11-09 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
    - current: ZDR for eligible enterprise customers via Enterprise Frontier Safeguards (private beta); 30-day retention for other customers. Why: The Fable 5.2 launch post (2026-11-09) is later than the June statement on Fable 5.
- also: anthropic/writing/resources/articles/bringing-claude-mythos-5-to-more-defenders.md:37-45 · Anthropic writing: resource article, published 2026-08-21, copied 2026-12-05 · § Making Claude Security available with Claude Mythos 5 for Enterprise customers
- also: anthropic/writing/news/redeploying-fable-5.md:33-43 · Anthropic writing: news, published 2026-06-30, copied 2026-12-05 · § Timeline and safeguard updates

## `models.haiku`: When should a host use Haiku 5.5 (high volume, low latency, short prompts), and when not?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:138-142 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Context against cost
  - conflict `api.long-context-premium`: Whether prompts over 200K tokens in the 1M context window cost a long-context premium and need a beta.
    - Public beta; prompts over 200K cost $6/$22.50 per MTok instead of $3/$15 (Sonnet 4) · anthropic/writing/resources/articles/1m-context.md:16-39 · 2025-08-12 · Anthropic writing: resource article, published 2025-08-12, copied 2026-12-05
    - GA with no long-context premium and no beta header for Opus 4.6 and Sonnet 4.6 · anthropic/writing/resources/articles/1m-context-ga.md:10-23 · 2026-03-13 · Anthropic writing: resource article, published 2026-03-13, copied 2026-12-05
    - Every current model has 1M context; only Haiku 5.5 prices by prompt length (over 100K at five times) · anthropic/writing/blog/which-claude-model-should-you-build-with.md:130-140 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: No long-context premium on current models except Haiku 5.5, whose price rises for prompts over 100K tokens; no beta header needed. Why: The 2026 posts are later and state the pricing that replaced the 2025 Sonnet 4 beta premium.
- decides: anthropic/writing/news/claude-haiku-5-5.md:14-18 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05 · § Claude Haiku 5.5
- decides: anthropic/writing/news/claude-haiku-5-5.md:169-175 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05 · § Further updates
- also: anthropic/writing/resources/articles/using-claude-opus-5-5-as-your-daily-driver-for-knowledge-work.md:31-31 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Using Claude Opus 5.5 as your daily driver for knowledge work
- also: anthropic/writing/news/claude-haiku-4-5.md:20-24 · Anthropic writing: news, published 2025-10-15, copied 2026-12-05 · § Introducing Claude Haiku 4.5

## `models.long-context-prompting`: How should long documents and questions be arranged in a prompt for good recall?

- decides: anthropic/writing/resources/articles/best-practices-for-prompt-engineering.md:389-399 · Anthropic writing: resource article, published 2025-11-10, copied 2026-12-05 · § Working with long content
- decides: anthropic/writing/news/prompting-long-context.md:68-71 · Anthropic writing: news, published 2023-09-23, copied 2026-12-05 · § Results
- decides: anthropic/writing/news/prompting-long-context.md:73-78 · Anthropic writing: news, published 2023-09-23, copied 2026-12-05 · § Results
- also: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:100-106 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Then: Repeat yourself
- also: anthropic/writing/resources/articles/claude-2-1-prompting.md:58-68 · Anthropic writing: resource article, published 2023-12-06, copied 2026-12-05 · § Prompting to effectively use the 200K token context window

## `models.model-history`: When were earlier Claude generations (3 to 4.6) released, and what did each introduce?

- decides: anthropic/writing/news/claude-opus-4-6.md:5-16 · Anthropic writing: news, published 2026-02-05, copied 2026-12-05
- decides: anthropic/writing/news/claude-4.md:5-16 · Anthropic writing: news, published 2025-05-22, copied 2026-12-05
- decides: anthropic/writing/news/claude-3-7-sonnet.md:5-14 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05
- also: anthropic/writing/news/claude-opus-4-5.md:5-18 · Anthropic writing: news, published 2025-11-24, copied 2026-12-05
- also: anthropic/writing/news/claude-3-family.md:5-16 · Anthropic writing: news, published 2024-03-04, copied 2026-12-05

## `models.newest-frontier`: Which are Anthropic's newest Claude models, and when were they released?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:32-34 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku
- decides: anthropic/writing/news/claude-fable-and-mythos-5-2.md:10-22 · Anthropic writing: news, published 2026-11-09, copied 2026-12-05
- also: anthropic/writing/news/claude-haiku-5-5.md:10-18 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05
- also: anthropic/writing/news/claude-sonnet-5-5.md:10-16 · Anthropic writing: news, published 2026-09-28, copied 2026-12-05 · § Claude Sonnet 5.5

## `models.opus-4-x`: What did Opus 4.7 and 4.8 change for builders?

- decides: anthropic/writing/news/claude-opus-4-8.md:116-118 · Anthropic writing: news, published 2026-05-28, copied 2026-12-05 · § A note on effort
- decides: anthropic/writing/news/claude-opus-4-7.md:245-249 · Anthropic writing: news, published 2026-04-16, copied 2026-12-05 · § Migrating from Opus 4.6 to Opus 4.7
- decides: anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-54 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05 · § Working with adaptive thinking
  - conflict `api.thinking-budget`: How a request sets how much Claude thinks: a fixed thinking token budget or adaptive thinking with an effort level.
    - Set a thinking budget of up to N tokens (up to 128K) via the API · anthropic/writing/news/claude-3-7-sonnet.md:26-28 · 2025-02-24 · Anthropic writing: news, published 2025-02-24, copied 2026-12-05
    - A fixed thinking budget is not supported on Opus 4.7; it uses adaptive thinking · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-52 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - Replace budget_tokens with an effort level; Opus 5.5 and Fable 5.2 always think · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-213 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: Adaptive thinking controlled by an effort level; manual budget_tokens is retired on current models. Why: The later dated posts (2026-04-16, 2026-11-09) describe the current models and say fixed budgets are unsupported or to be replaced by effort.
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
- also: anthropic/writing/news/claude-opus-4-8.md:106-112 · Anthropic writing: news, published 2026-05-28, copied 2026-12-05 · § Also launching today
- also: anthropic/writing/news/claude-opus-4-7.md:237-241 · Anthropic writing: news, published 2026-04-16, copied 2026-12-05 · § Also launching today

## `models.opus-5-5`: What is Opus 5.5 for, and how should it be prompted and run?

- decides: anthropic/writing/resources/articles/using-claude-opus-5-5-as-your-daily-driver-for-knowledge-work.md:12-16 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Using Claude Opus 5.5 as your daily driver for knowledge work
- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:72-85 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § THE FOUR MODELS SIDE BY SIDE
  - conflict `models.sonnet-5-5-cache-read-price`: The price of a Sonnet 5.5 cache read per million tokens.
    - $0.20 per million, same as Sonnet 5 · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:87-97 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - $0.10 per million, cut by 50% from $0.20 · anthropic/writing/news/claude-haiku-5-5.md:163-167 · 2026-10-07 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05
    - $0.10 per million · anthropic/writing/blog/which-claude-model-should-you-build-with.md:72-85 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: $0.10 per million tokens. Why: The Haiku 5.5 launch post (2026-10-07) announces the cut from $0.20 to $0.10, and the later model guide (2026-11-09) lists $0.10; the Sonnet 5.5 launch post copy already shows $0.10, so it appears edited after the cut.
- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:34-48 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § TRY THIS FIRST
- also: anthropic/writing/resources/articles/using-claude-opus-5-5-as-your-daily-driver-for-knowledge-work.md:68-73 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Change these prompting habits
- also: anthropic/writing/news/claude-opus-5-5.md:10-26 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05 · § Claude Opus 5.5

## `models.prompt-migration`: How should prompts change when moving to a newer model?

- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:228-230 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § Remove Sonnet 5 workarounds
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:234-240 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Check your prompts when you migrate
- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § Stop telling it to “think hard”
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
- also: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:36-40 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § The new rules of context engineering for Claude 5 generation models
- also: anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:61-67 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05 · § Behavior changes worth knowing

## `models.prompting`: What are Anthropic's prompting and context-engineering practices for current models?

- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:62-74 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Then: Give Claude rules
- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:76-86 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Then: Give Claude examples
  - conflict `agents.examples-in-prompts`: Whether to give Claude examples (few-shot, example usage in tool definitions) in an agent's prompt and tool descriptions.
    - A good tool definition often includes example usage · anthropic/writing/engineering/building-effective-agents.md:229-231 · 2024-12-19 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05
    - Few-shot examples: a best practice we continue to strongly advise (diverse, canonical examples) · anthropic/writing/engineering/effective-context-engineering-for-ai-agents.md:64-64 · 2025-09-29 · Anthropic writing: engineering post, published 2025-09-29, copied 2026-12-05
    - With the newest models, examples constrain Claude; design interfaces instead of giving examples · anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:76-86 · 2026-07-24 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05
    - current: For Claude 5 generation models, prefer expressive tool/parameter design and short descriptions over examples. Why: The 2026-07-24 post is the latest and explicitly lists "give Claude examples" as a former rule replaced by "design interfaces" for the newest models.
- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:136-148 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § CLAUDE.md
- also: anthropic/writing/resources/articles/best-practices-for-prompt-engineering.md:32-36 · Anthropic writing: resource article, published 2025-11-10, copied 2026-12-05 · § Be explicit and clear
- also: anthropic/writing/resources/articles/best-practices-for-prompt-engineering.md:119-125 · Anthropic writing: resource article, published 2025-11-10, copied 2026-12-05 · § Give permission to Claude to express uncertainty

## `models.refusal-fallback`: What happens when a model's safety classifiers flag a request, and how should a host handle refusals and fallbacks?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:214-216 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § CHECK COMPATIBILITY BEFORE MIGRATING
  - conflict `api.forced-tool-choice`: Whether a request can force Claude to call a tool with tool_choice of type any or tool.
    - Forced tool use is supported: developers can specify which tools Claude should use · anthropic/writing/resources/articles/tool-use-ga.md:28-33 · 2024-05-30 · Anthropic writing: resource article, published 2024-05-30, copied 2026-12-05
    - On Sonnet 5.5, tool_choice any or tool returns a 400 error; send auto with strict tools · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:168-170 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - tool_choice any or tool returns a 400 error on Sonnet 5.5, Opus 5.5 and Fable 5.2 · anthropic/writing/blog/which-claude-model-should-you-build-with.md:205-216 · 2026-11-09 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05
    - current: On current models (Sonnet 5.5, Opus 5.5, Fable 5.2) forced tool_choice is rejected; send auto, mark the tool strict and say in the prompt when to use it. Why: The 2026 posts are the later dated posts and name the current models; the 2024 post describes the Claude 3 family.
- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:266-272 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § REFUSALS AND FALLBACK
- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:229-252 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § 5. WHEN A MESSAGE IS FLAGGED
- also: anthropic/writing/news/claude-opus-5-5.md:416-420 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05 · § Safeguards
- also: anthropic/writing/resources/articles/bringing-claude-mythos-5-to-more-defenders.md:57-63 · Anthropic writing: resource article, published 2026-08-21, copied 2026-12-05 · § Expanding our Cyber Verification Program

## `models.rsp`: What does Anthropic's Responsible Scaling Policy commit to around deploying models?

- decides: anthropic/writing/news/responsible-scaling-policy-v3.md:58-64 · Anthropic writing: news, published 2026-02-24, copied 2026-12-05 · § Updating our Responsible Scaling Policy
- decides: anthropic/writing/news/responsible-scaling-policy-v3.md:68-72 · Anthropic writing: news, published 2026-02-24, copied 2026-12-05 · § 2. Frontier Safety Roadmap
- decides: anthropic/writing/news/responsible-scaling-policy-v3.md:84-90 · Anthropic writing: news, published 2026-02-24, copied 2026-12-05 · § 3. Risk Reports and external review
- also: anthropic/writing/news/claude-opus-5-5.md:398-402 · Anthropic writing: news, published 2026-09-22, copied 2026-12-05 · § Pacing the frontier
- also: anthropic/writing/news/activating-asl3-protections.md:10-16 · Anthropic writing: news, published 2025-05-22, copied 2026-12-05 · § Activating AI Safety Level 3 protections

## `models.safety-evals`: How should safety evals of a model be built, graded and reported?

- decides: anthropic/writing/engineering/building-strong-safety-evaluations.md:139-143 · Anthropic writing: engineering post, published 2026-11-13, copied 2026-12-05 · § Preregister
- decides: anthropic/writing/engineering/building-strong-safety-evaluations.md:173-175 · Anthropic writing: engineering post, published 2026-11-13, copied 2026-12-05 · § Where to start
- also: anthropic/writing/engineering/building-strong-safety-evaluations.md:34-36 · Anthropic writing: engineering post, published 2026-11-13, copied 2026-12-05 · § Run evals safely
- also: anthropic/writing/engineering/building-strong-safety-evaluations.md:155-157 · Anthropic writing: engineering post, published 2026-11-13, copied 2026-12-05 · § Document everything

## `models.sonnet-5-5`: What is Sonnet 5.5 for, and how should a builder use and tune it?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:46-50 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § TL;DR
- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:70-85 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § CHOOSING BETWEEN SONNET 5.5 AND OPUS 5.5
- decides: anthropic/writing/blog/building-with-claude-sonnet-5-5.md:220-226 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § TUNING
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.
- also: anthropic/writing/resources/articles/using-claude-opus-5-5-as-your-daily-driver-for-knowledge-work.md:31-35 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Using Claude Opus 5.5 as your daily driver for knowledge work
- also: anthropic/writing/news/claude-sonnet-5-5.md:14-16 · Anthropic writing: news, published 2026-09-28, copied 2026-12-05 · § Claude Sonnet 5.5

## `models.subagent-model`: Which model should subagents run on, and how is it set in Claude Code?

- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:160-179 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Put subagents on smaller models
- decides: anthropic/writing/blog/which-claude-model-should-you-build-with.md:185-187 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Put subagents on smaller models
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:220-226 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Moving down for lookups
- also: anthropic/writing/blog/which-claude-model-should-you-build-with.md:199-203 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Delegate bulk work to cheaper workers
- also: anthropic/writing/news/claude-haiku-5-5.md:14-16 · Anthropic writing: news, published 2026-10-07, copied 2026-12-05 · § Claude Haiku 5.5

## `models.swe-bench`: How did Anthropic build a minimal coding-agent scaffold for SWE-bench Verified, and what did it learn?

- decides: anthropic/writing/engineering/swe-bench-sonnet.md:14-18 · Anthropic writing: engineering post, published 2025-01-06, copied 2026-12-05 · § Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet
- decides: anthropic/writing/engineering/swe-bench-sonnet.md:28-34 · Anthropic writing: engineering post, published 2025-01-06, copied 2026-12-05 · § Achieving state-of-the-art
- also: anthropic/writing/engineering/swe-bench-sonnet.md:342-348 · Anthropic writing: engineering post, published 2025-01-06, copied 2026-12-05 · § Challenges
- also: anthropic/writing/engineering/swe-bench-sonnet.md:350-351 · Anthropic writing: engineering post, published 2025-01-06, copied 2026-12-05 · § Challenges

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
