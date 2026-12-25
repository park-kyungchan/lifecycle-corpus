Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Runtime: Claude Code and agent CLIs on the host (`runtime`)

How an agent runs on this host: Claude Code and other agent CLIs, the harness and its loop, hooks, skills, slash commands and plugins, instruction files and memory, permission modes and auto mode, sessions, worktrees, background and long runs.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

## `runtime.auto-mode`: When is auto mode the right permission mode, and what does its classifier block?

- decides: anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:22-22 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05 · § Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans
  - conflict `runtime.permission-default`: The default permission behavior of Claude Code (ask before each modifying action vs auto mode).
    - Read-only by default; must ask human approval before actions that modify code or systems · anthropic/writing/news/our-framework-for-developing-safe-and-trustworthy-agents.md:26-30 · 2025-08-04 · Anthropic writing: news, published 2025-08-04, copied 2026-12-05
    - Auto mode is the default for new sessions on Pro, Max and Team plans; a classifier reviews each tool call instead of prompts · anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:12-22 · 2026-08-07 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05
    - current: Auto mode is the default for new Claude Code sessions on Pro, Max, Ultra and Team plans (opt-in on Enterprise and cloud platforms at publication). Why: The 2026-08-07 post (updated 2026-10-22) is the later one and announces the change of default.
- decides: anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:170-170 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05 · § Getting started
- also: anthropic/writing/engineering/claude-code-auto-mode.md:45-53 · Anthropic writing: engineering post, published 2026-03-25, copied 2026-12-05 · § Threat model
- also: anthropic/writing/engineering/claude-code-auto-mode.md:130-134 · Anthropic writing: engineering post, published 2026-03-25, copied 2026-12-05 · § Results

## `runtime.claude-md`: What belongs in CLAUDE.md, and how long should it be?

- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:41-45 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § CLAUDE.md files
- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:56-64 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § CLAUDE.md files
- also: anthropic/writing/resources/articles/using-claude-md-files.md:279-285 · Anthropic writing: resource article, published 2025-11-25, copied 2026-12-05 · § Start simple, expand deliberately
- also: anthropic/writing/engineering/claude-code-best-practices.md:70-76 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05 · § b. Tune your `CLAUDE.md` files

## `runtime.claude-md-skills-hooks-subagents`: When should guidance go in CLAUDE.md, a skill, a hook or a subagent?

- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:127-127 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § Subagents
- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:182-194 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § When to use each method
- also: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:22-33 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § Steering Claude Code: when to use CLAUDE.md, skills, hooks, and subagents
- also: anthropic/writing/resources/articles/skills-explained.md:132-132 · Anthropic writing: resource article, published 2026-03-05, copied 2026-12-05 · § What are subagents?

## `runtime.cloud-sessions`: When should Claude Code run in the cloud or on own compute rather than locally?

- decides: anthropic/writing/blog/claude-code-in-the-cloud.md:124-128 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05 · § LOCAL OR CLOUD?
- decides: anthropic/writing/resources/articles/run-claude-code-sessions-on-your-own-compute.md:12-14 · Anthropic writing: resource article, published 2026-08-06, copied 2026-12-05 · § Run Claude Code sessions on your own compute
- also: anthropic/writing/blog/claude-code-in-the-cloud.md:109-122 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05 · § LOCAL OR CLOUD?
- also: anthropic/writing/blog/claude-code-in-the-cloud.md:302-311 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05 · § HABITS THAT PAY OFF

## `runtime.config-review`: When should CLAUDE.md, skills and hooks be reviewed or pruned as models change?

- decides: anthropic/writing/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start.md:86-92 · Anthropic writing: resource article, published 2026-05-14, copied 2026-12-05 · § Actively maintaining CLAUDE.md files as model intelligence evolves
- also: anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:157-165 · Anthropic writing: claude.dev blog post, published 2026-11-16, copied 2026-12-05 · § Turn misses into rules

## `runtime.dynamic-workflows`: When should a task run as a dynamic workflow (a harness the agent writes) in Claude Code?

- decides: anthropic/writing/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code.md:74-84 · Anthropic writing: claude.dev blog post, published 2026-06-02, copied 2026-12-05 · § WHY DYNAMIC WORKFLOWS
- decides: anthropic/writing/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code.md:212-218 · Anthropic writing: claude.dev blog post, published 2026-06-02, copied 2026-12-05 · § WHEN NOT TO USE DYNAMIC WORKFLOWS
- also: anthropic/writing/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code.md:188-194 · Anthropic writing: claude.dev blog post, published 2026-06-02, copied 2026-12-05 · § Triaging at scale
- also: anthropic/writing/resources/articles/introducing-dynamic-workflows-in-claude-code.md:22-27 · Anthropic writing: resource article, published 2026-05-28, copied 2026-12-05 · § Introducing dynamic workflows in Claude Code

## `runtime.effort-level`: Which effort level should a Claude Code session use, and when to raise or lower it?

- decides: anthropic/writing/blog/spending-your-effort.md:88-97 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § Takeaways
- decides: anthropic/writing/blog/spending-your-effort.md:171-180 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § When to use different effort levels in Claude Code
  - conflict `runtime.effort-per-task`: Whether to tune effort per task or keep it as a general preference.
    - Use the default; treat effort as a general preference, not a task-by-task decision · anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:115-119 · 2026-07-07 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05
    - Pick low/medium/high/max by task and vary it even mid-conversation with /effort · anthropic/writing/blog/spending-your-effort.md:171-180 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - On Opus 5.6 start at medium, the default; levels don't map across models, so retest what you used with Opus 5.5, and try low where you can check quickly · anthropic/writing/blog/getting-the-most-out-of-opus-5-6.md:433-433 · 2026-12-21 · Anthropic writing: claude.dev blog post, published 2026-12-21, copied 2026-12-25
    - current: Vary effort by task (medium to start, low where the result is quickly checked, higher where a gain was measured) and retest it on each new model. Why: The later dated posts (2026-09-25, 2026-12-21) recommend per-task effort; the newest, for Opus 5.6, adds that levels don't map across models.
- also: anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:115-119 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05 · § Picking an effort level
  - conflict `runtime.effort-per-task`: as above
- also: anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:145-147 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05 · § Effort: Claude didn’t try hard enough

## `runtime.explore-plan-code`: Should Claude Code explore and plan (plan mode) before it writes code?

- decides: anthropic/writing/blog/claude-code-in-the-cloud.md:164-166 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05 · § 3. Plan at your desk, build in the cloud, finish in your terminal
- decides: anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:331-336 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05 · § KEEP IN MIND
  - conflict `runtime.effort-change-cache`: Whether changing the effort level in the middle of a Claude Code conversation breaks the prompt cache.
    - Effort is part of the cache key; /effort mid-conversation re-prefills the whole conversation · anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:94-104 · 2026-08-14 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05
    - Newest models respond to effort without breaking the prompt cache · anthropic/writing/blog/spending-your-effort.md:32-32 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - With an API key or a subscription an effort change keeps your cache; on a cloud provider or gateway change it at a break · anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:331-336 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - On Sonnet 5.5, changing the top-level effort between requests invalidates the cache; per-message effort (beta) keeps it · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:264-264 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Depends on setup: on Opus 5.5 / Fable 5.1 with an API key or subscription it keeps the cache; on a cloud provider or gateway, or a top-level change on Sonnet 5.5, it breaks it. Why: The 2026-09 posts are later than the 2026-08-14 guidance and describe the newer models; they differ by model and access path, so cite the one that matches the host's setup.
- decides: anthropic/writing/resources/articles/the-ai-native-sdlc-playbook.md:247-253 · Anthropic writing: resource article, published 2026-08-21, copied 2026-12-05 · § Claude Code plan mode as the default starting point
- also: anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:32-32 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05 · § Comparing manual review to auto mode
- also: anthropic/writing/engineering/claude-code-best-practices.md:148-161 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05 · § a. Explore, plan, code, commit
  - conflict `models.thinking-prompts`: Whether to put "think hard" / "think carefully" style lines in prompts to make Claude think more.
    - Use "think" < "think hard" < "think harder" < "ultrathink" to raise the thinking budget when planning · anthropic/writing/engineering/claude-code-best-practices.md:148-157 · 2025-04-18 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05
    - to get more thinking, prompt "Think carefully and step-by-step" (Opus 4.7) · anthropic/writing/resources/articles/best-practices-for-using-claude-opus-4-7-with-claude-code.md:50-59 · 2026-04-16 · Anthropic writing: resource article, published 2026-04-16, copied 2026-12-05
    - remove "think carefully" and "think step by step" lines; change effort instead (Opus 5.5) · anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:64-70 · 2026-09-22 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05
    - asking in the system prompt to think less does not reliably reduce it; lower effort (Sonnet 5.5) · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:222-226 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Remove thinking-steering lines and use the effort setting on current models. Why: The Opus 5.5 and Sonnet 5.5 guides (2026-09) are the latest dated posts and describe models that always think or think by default; the 2025 Claude Code best practices and the Opus 4.7 guidance predate them.

## `runtime.harness-caching`: How should a harness keep its prompt cache intact: prefix order, and what not to change mid-session?

- decides: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:46-57 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § LAY OUT YOUR PROMPT FOR CACHING
- decides: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:61-65 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § USE MESSAGES FOR UPDATES
- decides: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:75-77 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § NEVER ADD OR REMOVE TOOLS MID-SESSION
- also: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:94-104 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § Prompt caching
  - conflict `runtime.effort-change-cache`: Whether changing the effort level in the middle of a Claude Code conversation breaks the prompt cache.
    - Effort is part of the cache key; /effort mid-conversation re-prefills the whole conversation · anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:94-104 · 2026-08-14 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05
    - Newest models respond to effort without breaking the prompt cache · anthropic/writing/blog/spending-your-effort.md:32-32 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - With an API key or a subscription an effort change keeps your cache; on a cloud provider or gateway change it at a break · anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:331-336 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
    - On Sonnet 5.5, changing the top-level effort between requests invalidates the cache; per-message effort (beta) keeps it · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:264-264 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
    - current: Depends on setup: on Opus 5.5 / Fable 5.1 with an API key or subscription it keeps the cache; on a cloud provider or gateway, or a top-level change on Sonnet 5.5, it breaks it. Why: The 2026-09 posts are later than the 2026-08-14 guidance and describe the newer models; they differ by model and access path, so cite the one that matches the host's setup.
- also: anthropic/writing/blog/lessons-from-building-claude-code-prompt-caching-is-everything.md:115-123 · Anthropic writing: claude.dev blog post, published 2026-04-30, copied 2026-12-05 · § LESSONS LEARNED

## `runtime.hooks-enforcement`: Should a rule that must always hold be enforced by a hook rather than by instructions?

- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:149-151 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § Hooks
- decides: anthropic/writing/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more.md:186-188 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § When to use each method
- also: anthropic/writing/resources/articles/how-to-configure-hooks.md:34-34 · Anthropic writing: resource article, published 2025-12-11, copied 2026-12-05 · § Why use hooks in Claude Code?
- also: anthropic/writing/resources/articles/how-to-configure-hooks.md:344-350 · Anthropic writing: resource article, published 2025-12-11, copied 2026-12-05 · § How hooks respond

## `runtime.html-output`: When should Claude Code produce HTML rather than Markdown for output a human reads?

- decides: anthropic/writing/blog/using-claude-code-the-unreasonable-effectiveness-of-html.md:34-38 · Anthropic writing: claude.dev blog post, published 2026-05-20, copied 2026-12-05 · § Using Claude Code: The unreasonable effectiveness of HTML
- decides: anthropic/writing/blog/using-claude-code-the-unreasonable-effectiveness-of-html.md:67-71 · Anthropic writing: claude.dev blog post, published 2026-05-20, copied 2026-12-05 · § Visual clarity and ease of reading
- also: anthropic/writing/blog/using-claude-code-the-unreasonable-effectiveness-of-html.md:213-215 · Anthropic writing: claude.dev blog post, published 2026-05-20, copied 2026-12-05 · § Isn’t it less efficient?
- also: anthropic/writing/blog/using-claude-code-the-unreasonable-effectiveness-of-html.md:225-227 · Anthropic writing: claude.dev blog post, published 2026-05-20, copied 2026-12-05 · § STAYING IN THE LOOP WITH CLAUDE

## `runtime.large-codebases`: How should Claude Code be set up for a large codebase?

- decides: anthropic/writing/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start.md:73-77 · Anthropic writing: resource article, published 2026-05-14, copied 2026-12-05 · § Making the codebase navigable at scale
- decides: anthropic/writing/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start.md:78-79 · Anthropic writing: resource article, published 2026-05-14, copied 2026-12-05 · § Making the codebase navigable at scale
- also: anthropic/writing/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start.md:82-82 · Anthropic writing: resource article, published 2026-05-14, copied 2026-12-05 · § Making the codebase navigable at scale
- also: anthropic/writing/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development.md:84-90 · Anthropic writing: resource article, published 2026-04-28, copied 2026-12-05 · § Advice for developers working on legacy codebases

## `runtime.long-run-stops`: What should CLAUDE.md say about when Claude stops to ask and when it keeps going on a long run?

- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-6.md:390-403 · Anthropic writing: claude.dev blog post, published 2026-12-21, copied 2026-12-25 · § Tell it how closely to review
- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:99-105 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § Tell it which stops you want
- decides: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:118-122 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § Tell it which stops you want
- also: anthropic/writing/blog/getting-the-most-out-of-opus-5-5.md:144-150 · Anthropic writing: claude.dev blog post, published 2026-09-22, copied 2026-12-05 · § Keep the task list in a file

## `runtime.model-in-claude-code`: Which model should Claude Code run for a given task, and when to switch to a larger or smaller one?

- decides: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:45-49 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § Model
- decides: anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:135-143 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05 · § Model: The problem was too hard
- also: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:162-162 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § Subagents
- also: anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:171-175 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05 · § Effort, model, and token consumption

## `runtime.mods`: What are Claude Code mods and when should one be built?

- decides: anthropic/writing/resources/articles/claude-code-mods.md:14-16 · Anthropic writing: resource article, published 2026-10-01, copied 2026-12-05 · § Customize Claude Code with mods
- decides: anthropic/writing/resources/articles/claude-code-mods.md:20-22 · Anthropic writing: resource article, published 2026-10-01, copied 2026-12-05 · § Why we built mods
- also: anthropic/writing/blog/getting-started-with-claude-code-mods.md:32-34 · Anthropic writing: claude.dev blog post, published 2026-10-01, copied 2026-12-05 · § Getting started with Claude Code mods
- also: anthropic/writing/resources/articles/claude-code-mods.md:45-49 · Anthropic writing: resource article, published 2026-10-01, copied 2026-12-05 · § Mods for teams and enterprises

## `runtime.parallel-sessions`: How should several Claude Code sessions run in parallel (worktrees, agent view)?

- decides: anthropic/writing/blog/claude-code-in-the-cloud.md:32-38 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05 · § Claude Code in the cloud: a field guide to cloud sessions
  - conflict `runtime.cloud-sessions-availability`: Which plans can run Claude Code cloud sessions (Claude Code on the web) and on what terms.
    - Research preview for Pro and Max users · anthropic/writing/resources/articles/claude-code-on-the-web.md:46-50 · 2025-10-20 · Anthropic writing: resource article, published 2025-10-20, copied 2026-12-05
    - Included with Pro, Max, Team, or Enterprise plans at no additional cost, drawing on the same usage limits · anthropic/writing/blog/claude-code-in-the-cloud.md:38-42 · 2026-10-06 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05
    - current: Cloud sessions come with Pro, Max, Team and Enterprise plans at no separate compute charge. Why: The later dated post (2026-10-06); the 2025 article also carries a GA update note dated 2026-09-23.
- decides: anthropic/writing/resources/articles/agent-view-in-claude-code.md:12-16 · Anthropic writing: resource article, published 2026-05-11, copied 2026-12-05 · § Agent view in Claude Code
- also: anthropic/writing/resources/articles/claude-code-desktop-redesign.md:18-26 · Anthropic writing: resource article, published 2026-04-14, copied 2026-12-05 · § The new desktop experience
- also: anthropic/writing/engineering/claude-code-best-practices.md:366-370 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05 · § c. Use git worktrees

## `runtime.plugins`: When should skills, commands, hooks and MCP servers be packaged as a plugin?

- decides: anthropic/writing/resources/articles/build-plugins-for-claude.md:47-51 · Anthropic writing: resource article, published 2026-09-25, copied 2026-12-05 · § Start building plugins for Claude
- decides: anthropic/writing/blog/lessons-from-building-claude-code-how-we-use-skills.md:252-261 · Anthropic writing: claude.dev blog post, published 2026-06-03, copied 2026-12-05 · § DISTRIBUTING SKILLS
- also: anthropic/writing/resources/articles/claude-code-plugins.md:25-29 · Anthropic writing: resource article, published 2025-10-09, copied 2026-12-05 · § Share your Claude Code setup with plugins
- also: anthropic/writing/resources/articles/claude-code-plugins.md:31-39 · Anthropic writing: resource article, published 2025-10-09, copied 2026-12-05 · § Use cases

## `runtime.quality-regressions`: When Claude Code quality seems to drop, what did Anthropic find caused it, and how should users report it?

- decides: anthropic/writing/engineering/april-23-postmortem.md:20-26 · Anthropic writing: engineering post, published 2026-04-23, copied 2026-12-05 · § An update on recent Claude Code quality reports
- decides: anthropic/writing/engineering/april-23-postmortem.md:94-94 · Anthropic writing: engineering post, published 2026-04-23, copied 2026-12-05 · § Going forward
- also: anthropic/writing/engineering/april-23-postmortem.md:86-90 · Anthropic writing: engineering post, published 2026-04-23, copied 2026-12-05 · § Going forward
- also: anthropic/writing/engineering/a-postmortem-of-three-recent-issues.md:18-20 · Anthropic writing: engineering post, published 2025-09-17, copied 2026-12-05 · § A postmortem of three recent issues

## `runtime.routines-loops`: How should recurring or looping work be run with Claude Code (routines, loops)?

- decides: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:150-150 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § How many turns it stays there
- decides: anthropic/writing/resources/articles/getting-started-with-loops.md:87-102 · Anthropic writing: resource article, published 2026-06-30, copied 2026-12-05 · § Time-based loop (/loop and /schedule)
- decides: anthropic/writing/resources/articles/getting-started-with-loops.md:139-148 · Anthropic writing: resource article, published 2026-06-30, copied 2026-12-05 · § Managing token usage
- also: anthropic/writing/resources/articles/introducing-routines-in-claude-code.md:14-16 · Anthropic writing: resource article, published 2026-04-14, copied 2026-12-05 · § Introducing routines in Claude Code
- also: anthropic/writing/resources/articles/introducing-routines-in-claude-code.md:76-78 · Anthropic writing: resource article, published 2026-04-14, copied 2026-12-05 · § Getting started

## `runtime.sandboxing`: Should Claude Code run in a sandbox with filesystem and network isolation instead of approving each command?

- decides: anthropic/writing/engineering/claude-code-sandboxing.md:14-16 · Anthropic writing: engineering post, published 2025-10-20, copied 2026-12-05 · § **Beyond permission prompts:** making Claude Code more secure and autonomous
- decides: anthropic/writing/engineering/claude-code-sandboxing.md:26-35 · Anthropic writing: engineering post, published 2025-10-20, copied 2026-12-05 · § Sandboxing: a safer and more autonomous approach
- also: anthropic/writing/engineering/claude-code-auto-mode.md:12-14 · Anthropic writing: engineering post, published 2026-03-25, copied 2026-12-05 · § **How we built Claude Code auto mode:** a safer way to skip permissions
- also: anthropic/writing/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous.md:28-37 · Anthropic writing: resource article, published 2025-10-08, copied 2026-12-05 · § Sandboxing: a safer and more autonomous approach

## `runtime.session-management`: When should a long Claude Code session be compacted, cleared or restarted, and how is 1M context used?

- decides: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:142-148 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § How many turns it stays there
- decides: anthropic/writing/resources/articles/using-claude-code-session-management-and-1m-context.md:48-54 · Anthropic writing: resource article, published 2026-04-15, copied 2026-12-05 · § When to start a new session
- decides: anthropic/writing/resources/articles/using-claude-code-session-management-and-1m-context.md:76-84 · Anthropic writing: resource article, published 2026-04-15, copied 2026-12-05 · § What causes a bad autocompact?
- also: anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:14-21 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05 · § TL;DR
- also: anthropic/writing/resources/articles/using-claude-code-session-management-and-1m-context.md:104-112 · Anthropic writing: resource article, published 2026-04-15, copied 2026-12-05 · § Subagents and fresh context windows

## `runtime.shipping-prs`: How should work from Claude Code be reviewed and shipped after a pull request is opened?

- decides: anthropic/writing/blog/the-work-after-you-open-a-pr.md:144-146 · Anthropic writing: claude.dev blog post, published 2026-11-24, copied 2026-12-05 · § Only run the watch on repos you trust
- decides: anthropic/writing/blog/the-work-after-you-open-a-pr.md:389-393 · Anthropic writing: claude.dev blog post, published 2026-11-24, copied 2026-12-05 · § THINGS TO TRY THIS WEEK
- decides: anthropic/writing/blog/solving-code-review-at-anthropic.md:241-246 · Anthropic writing: claude.dev blog post, published 2026-10-15, copied 2026-12-05 · § Approval
- also: anthropic/writing/blog/the-work-after-you-open-a-pr.md:178-189 · Anthropic writing: claude.dev blog post, published 2026-11-24, copied 2026-12-05 · § Claude escalates bigger calls to you
- also: anthropic/writing/blog/the-work-after-you-open-a-pr.md:300-302 · Anthropic writing: claude.dev blog post, published 2026-11-24, copied 2026-12-05 · § Standardizing the post-PR process

## `runtime.skills-authoring`: How should a skill for Claude Code be written and scoped?

- decides: anthropic/writing/blog/lessons-from-building-claude-code-how-we-use-skills.md:153-155 · Anthropic writing: claude.dev blog post, published 2026-06-03, copied 2026-12-05 · § Don’t state the obvious
- decides: anthropic/writing/blog/lessons-from-building-claude-code-how-we-use-skills.md:159-163 · Anthropic writing: claude.dev blog post, published 2026-06-03, copied 2026-12-05 · § Build a gotchas section
- decides: anthropic/writing/blog/lessons-from-building-claude-code-how-we-use-skills.md:207-213 · Anthropic writing: claude.dev blog post, published 2026-06-03, copied 2026-12-05 · § Write descriptions for the model, not for humans
- also: anthropic/writing/blog/lessons-from-building-claude-code-how-we-use-skills.md:185-193 · Anthropic writing: claude.dev blog post, published 2026-06-03, copied 2026-12-05 · § Avoid railroading Claude
- also: anthropic/writing/resources/articles/how-to-create-skills-key-steps-limitations-and-examples.md:130-134 · Anthropic writing: resource article, published 2025-11-19, copied 2026-12-05 · § Skill triggering

## `runtime.subagents-when`: When should Claude Code hand work to a subagent instead of doing it in the main session?

- decides: anthropic/writing/resources/articles/subagents-in-claude-code.md:82-82 · Anthropic writing: resource article, published 2026-04-07, copied 2026-12-05 · § Pipeline workflows
- decides: anthropic/writing/resources/articles/subagents-in-claude-code.md:220-230 · Anthropic writing: resource article, published 2026-04-07, copied 2026-12-05 · § When shouldn’t you use subagents?
- also: anthropic/writing/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop.md:28-34 · Anthropic writing: resource article, published 2026-10-22, copied 2026-12-05 · § Building agents: When to fold subagents into your main agent loop

## `runtime.verification`: How should Claude Code verify its own work before calling a task done?

- decides: anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:93-103 · Anthropic writing: claude.dev blog post, published 2026-11-16, copied 2026-12-05 · § Verification means running the change
- decides: anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:105-107 · Anthropic writing: claude.dev blog post, published 2026-11-16, copied 2026-12-05 · § Failing tests require human attention
- decides: anthropic/writing/blog/how-the-claude-code-team-thinks-about-verification.md:125-131 · Anthropic writing: claude.dev blog post, published 2026-11-16, copied 2026-12-05 · § Changes can't modify their own checks
- also: anthropic/writing/resources/articles/building-verification-loops-in-claude-code-with-skills.md:28-30 · Anthropic writing: resource article, published 2026-07-22, copied 2026-12-05 · § What is a verification loop?
- also: anthropic/writing/engineering/claude-code-best-practices.md:163-175 · Anthropic writing: engineering post, published 2025-04-18, copied 2026-12-05 · § b. Write tests, commit; code, iterate, commit

## Conflict `runtime.cloud-sessions-availability`: Which plans can run Claude Code cloud sessions (Claude Code on the web) and on what terms.

- Research preview for Pro and Max users · anthropic/writing/resources/articles/claude-code-on-the-web.md:46-50 · 2025-10-20 · Anthropic writing: resource article, published 2025-10-20, copied 2026-12-05
- Included with Pro, Max, Team, or Enterprise plans at no additional cost, drawing on the same usage limits · anthropic/writing/blog/claude-code-in-the-cloud.md:38-42 · 2026-10-06 · Anthropic writing: claude.dev blog post, published 2026-10-06, copied 2026-12-05
- current: Cloud sessions come with Pro, Max, Team and Enterprise plans at no separate compute charge. Why: The later dated post (2026-10-06); the 2025 article also carries a GA update note dated 2026-09-23.

## Conflict `runtime.code-review-status`: Release status and typical duration of the managed Code Review service for Claude Code.

- Research preview in beta for Team and Enterprise; average review about 20 minutes · anthropic/writing/resources/articles/code-review.md:28-54 · 2026-03-09 · Anthropic writing: resource article, published 2026-03-09, copied 2026-12-05
- Code Review listed as research preview · anthropic/writing/resources/articles/building-verification-loops-in-claude-code-with-skills.md:32-38 · 2026-07-22 · Anthropic writing: resource article, published 2026-07-22, copied 2026-12-05
- Generally available for Team and Enterprise; most reviews 6-10 minutes · anthropic/writing/resources/articles/code-review-is-now-generally-available.md:10-30 · 2026-10-15 · Anthropic writing: resource article, published 2026-10-15, copied 2026-12-05
- current: Generally available for Team and Enterprise; most reviews finish in 6-10 minutes. Why: The later dated post (2026-10-15) announces GA and the faster reviews.

## Conflict `runtime.effort-change-cache`: Whether changing the effort level in the middle of a Claude Code conversation breaks the prompt cache.

- Effort is part of the cache key; /effort mid-conversation re-prefills the whole conversation · anthropic/writing/resources/articles/maximizing-the-value-of-your-claude-code-sessions.md:94-104 · 2026-08-14 · Anthropic writing: resource article, published 2026-08-14, copied 2026-12-05
- Newest models respond to effort without breaking the prompt cache · anthropic/writing/blog/spending-your-effort.md:32-32 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
- With an API key or a subscription an effort change keeps your cache; on a cloud provider or gateway change it at a break · anthropic/writing/blog/what-a-task-costs-on-opus-5-5.md:331-336 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
- On Sonnet 5.5, changing the top-level effort between requests invalidates the cache; per-message effort (beta) keeps it · anthropic/writing/blog/building-with-claude-sonnet-5-5.md:264-264 · 2026-09-28 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05
- current: Depends on setup: on Opus 5.5 / Fable 5.1 with an API key or subscription it keeps the cache; on a cloud provider or gateway, or a top-level change on Sonnet 5.5, it breaks it. Why: The 2026-09 posts are later than the 2026-08-14 guidance and describe the newer models; they differ by model and access path, so cite the one that matches the host's setup.

## Conflict `runtime.effort-per-task`: Whether to tune effort per task or keep it as a general preference.

- Use the default; treat effort as a general preference, not a task-by-task decision · anthropic/writing/resources/articles/claude-model-and-effort-level-in-claude-code.md:115-119 · 2026-07-07 · Anthropic writing: resource article, published 2026-07-07, copied 2026-12-05
- Pick low/medium/high/max by task and vary it even mid-conversation with /effort · anthropic/writing/blog/spending-your-effort.md:171-180 · 2026-09-25 · Anthropic writing: claude.dev blog post, published 2026-09-25, copied 2026-12-05
- On Opus 5.6 start at medium, the default; levels don't map across models, so retest what you used with Opus 5.5, and try low where you can check quickly · anthropic/writing/blog/getting-the-most-out-of-opus-5-6.md:433-433 · 2026-12-21 · Anthropic writing: claude.dev blog post, published 2026-12-21, copied 2026-12-25
- current: Vary effort by task (medium to start, low where the result is quickly checked, higher where a gain was measured) and retest it on each new model. Why: The later dated posts (2026-09-25, 2026-12-21) recommend per-task effort; the newest, for Opus 5.6, adds that levels don't map across models.

## Conflict `runtime.permission-default`: The default permission behavior of Claude Code (ask before each modifying action vs auto mode).

- Read-only by default; must ask human approval before actions that modify code or systems · anthropic/writing/news/our-framework-for-developing-safe-and-trustworthy-agents.md:26-30 · 2025-08-04 · Anthropic writing: news, published 2025-08-04, copied 2026-12-05
- Auto mode is the default for new sessions on Pro, Max and Team plans; a classifier reviews each tool call instead of prompts · anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:12-22 · 2026-08-07 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05
- current: Auto mode is the default for new Claude Code sessions on Pro, Max, Ultra and Team plans (opt-in on Enterprise and cloud platforms at publication). Why: The 2026-08-07 post (updated 2026-10-22) is the later one and announces the change of default.
