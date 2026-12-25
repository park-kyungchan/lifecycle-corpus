Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Agents: design, subagents, Agent SDK, managed agents, MCP (`agents`)

How an agent is designed and composed: the agent loop, subagents and multi-agent teams, orchestration and delegation, the Claude Agent SDK, Managed Agents, MCP servers and tool design, harnesses for long tasks, and agent memory.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

## `agents.agent-sdk`: What does the Claude Agent SDK give an agent builder, and what loop does it follow?

- decides: anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:24-30 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Giving Claude a computer
- decides: anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:32-41 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Creating new types of agents
- decides: anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:121-125 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Verify your work
- also: anthropic/writing/news/apple-xcode-claude-agent-sdk.md:14-16 · Anthropic writing: news, published 2026-02-03, copied 2026-12-05 · § Apple’s Xcode now supports the Claude Agent SDK
- also: anthropic/writing/resources/articles/building-agents-with-the-claude-agent-sdk.md:16-20 · Anthropic writing: resource article, published 2025-09-29, copied 2026-12-05 · § Building agents with the Claude Agent SDK

## `agents.always-on`: How should an always-on agent (running continuously, on events) be built?

- decides: anthropic/writing/resources/articles/building-always-on-agents.md:44-50 · Anthropic writing: resource article, published 2026-11-13, copied 2026-12-05 · § Event inbox
- decides: anthropic/writing/resources/articles/building-always-on-agents.md:119-125 · Anthropic writing: resource article, published 2026-11-13, copied 2026-12-05 · § Permissions
- decides: anthropic/writing/resources/articles/building-always-on-agents.md:143-147 · Anthropic writing: resource article, published 2026-11-13, copied 2026-12-05 · § Outbox
- also: anthropic/writing/resources/articles/building-always-on-agents.md:24-28 · Anthropic writing: resource article, published 2026-11-13, copied 2026-12-05 · § The cycle behind the always-on agent
- also: anthropic/writing/resources/articles/building-always-on-agents.md:32-40 · Anthropic writing: resource article, published 2026-11-13, copied 2026-12-05 · § The core primitives

## `agents.automations`: How should scheduled agent automations be designed to stay reliable?

- decides: anthropic/writing/blog/building-effective-agent-automations.md:121-125 · Anthropic writing: claude.dev blog post, published 2026-10-08, copied 2026-12-05 · § Read from where you left off
- decides: anthropic/writing/blog/building-effective-agent-automations.md:152-156 · Anthropic writing: claude.dev blog post, published 2026-10-08, copied 2026-12-05 · § Confirm the post landed before recording it
- decides: anthropic/writing/blog/building-effective-agent-automations.md:308-310 · Anthropic writing: claude.dev blog post, published 2026-10-08, copied 2026-12-05 · § Set the spending cap from real runs
- also: anthropic/writing/blog/building-effective-agent-automations.md:127-131 · Anthropic writing: claude.dev blog post, published 2026-10-08, copied 2026-12-05 · § Don't mistake a failed read for a quiet day
- also: anthropic/writing/blog/building-effective-agent-automations.md:280-282 · Anthropic writing: claude.dev blog post, published 2026-10-08, copied 2026-12-05 · § Re-read your preferences at the start of every run

## `agents.code-execution-mcp`: Should an agent call MCP tools directly or write code that calls them?

- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:56-58 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § Design for code orchestration when your surface is large
- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:86-90 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § Process tool results in code with programmatic tool calling
- decides: anthropic/writing/engineering/code-execution-with-mcp.md:81-83 · Anthropic writing: engineering post, published 2025-11-04, copied 2026-12-05 · § Code execution with MCP improves context efficiency
- also: anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:58-58 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05 · § 2. Strip your agent harness down: ask what you can stop doing
- also: anthropic/writing/engineering/code-execution-with-mcp.md:256-256 · Anthropic writing: engineering post, published 2025-11-04, copied 2026-12-05 · § State persistence and skills

## `agents.computer-use`: How should an agent use a computer or browser well and safely?

- decides: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:20-22 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Getting started: resolution and scaling
- decides: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:137-143 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Model selection for clicking tasks
- decides: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:409-413 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Best practices regardless of classifier use
- also: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:108-110 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Content ordering in the messages array
- also: anthropic/writing/news/developing-computer-use.md:44-46 · Anthropic writing: news, published 2024-10-22, copied 2026-12-05 · § Making computer use safe

## `agents.context-engineering`: How should an agent's context (system prompt, CLAUDE.md, skills, references) be curated for current Claude models?

- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:42-52 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § UNHOBBLING CLAUDE
- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:88-98 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Then: Put it all upfront
- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:136-140 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § CLAUDE.md
- also: anthropic/writing/engineering/effective-context-engineering-for-ai-agents.md:74-80 · Anthropic writing: engineering post, published 2025-09-29, copied 2026-12-05 · § Context retrieval and agentic search
- also: anthropic/writing/engineering/effective-context-engineering-for-ai-agents.md:130-134 · Anthropic writing: engineering post, published 2025-09-29, copied 2026-12-05 · § Conclusion

## `agents.coordination-patterns`: Which coordination pattern should a multi-agent system use (orchestrator-subagent, agent teams, message bus, shared state)?

- decides: anthropic/writing/resources/articles/multi-agent-coordination-patterns.md:152-161 · Anthropic writing: resource article, published 2026-04-10, copied 2026-12-05 · § Orchestrator-subagent vs. agent teams
- decides: anthropic/writing/resources/articles/multi-agent-coordination-patterns.md:163-172 · Anthropic writing: resource article, published 2026-04-10, copied 2026-12-05 · § Orchestrator-subagent vs. message bus
- decides: anthropic/writing/resources/articles/multi-agent-coordination-patterns.md:198-213 · Anthropic writing: resource article, published 2026-04-10, copied 2026-12-05 · § Getting started
- also: anthropic/writing/resources/articles/multi-agent-coordination-patterns.md:14-22 · Anthropic writing: resource article, published 2026-04-10, copied 2026-12-05 · § Multi-agent coordination patterns: Five approaches and when to use them
- also: anthropic/writing/resources/articles/building-multi-agent-systems-when-and-how-to-use-them.md:243-251 · Anthropic writing: resource article, published 2026-01-23, copied 2026-12-05 · § Context-centric decomposition

## `agents.dedicated-tools`: When should an agent action get its own dedicated tool instead of going through bash or code execution?

- decides: anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:130-134 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05 · § 3. Set boundaries carefully in your harness design
- decides: anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:144-144 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05 · § 3. Set boundaries carefully in your harness design

## `agents.eval-noise`: How much does infrastructure noise move agentic eval scores, and how to control it?

- decides: anthropic/writing/engineering/infrastructure-noise.md:60-64 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § What we recommend
- decides: anthropic/writing/engineering/infrastructure-noise.md:66-66 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § What we recommend
- decides: anthropic/writing/engineering/infrastructure-noise.md:68-74 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § Why we care
- also: anthropic/writing/engineering/infrastructure-noise.md:14-14 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § Quantifying infrastructure noise in agentic coding evals
- also: anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:315-317 · Anthropic writing: engineering post, published 2026-01-09, copied 2026-12-05 · § Design the eval harness and graders

## `agents.evals`: How should an agent be evaluated (tasks, graders, trials, hillclimbing without overfitting)?

- decides: anthropic/writing/blog/automating-eval-design-and-hillclimbing.md:38-45 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § EVAL DESIGN
- decides: anthropic/writing/blog/automating-eval-design-and-hillclimbing.md:113-127 · Anthropic writing: claude.dev blog post, published 2026-09-28, copied 2026-12-05 · § Overfitting
- decides: anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:319-323 · Anthropic writing: engineering post, published 2026-01-09, copied 2026-12-05 · § Design the eval harness and graders
- also: anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:32-35 · Anthropic writing: engineering post, published 2026-01-09, copied 2026-12-05 · § The structure of an evaluation
- also: anthropic/writing/engineering/demystifying-evals-for-ai-agents.md:293-297 · Anthropic writing: engineering post, published 2026-01-09, copied 2026-12-05 · § Collect tasks for the initial eval dataset

## `agents.human-agent-teams`: How should humans and agents divide work and build trust in a shared team?

- decides: anthropic/writing/resources/articles/building-effective-human-agent-teams.md:38-40 · Anthropic writing: resource article, published 2026-06-24, copied 2026-12-05 · § Lesson 1: Work in public and give agents broad context
- decides: anthropic/writing/resources/articles/building-effective-human-agent-teams.md:57-67 · Anthropic writing: resource article, published 2026-06-24, copied 2026-12-05 · § Lesson 2: Every human and agent get a defined role with the right tools for the job
- decides: anthropic/writing/resources/articles/building-effective-human-agent-teams.md:106-108 · Anthropic writing: resource article, published 2026-06-24, copied 2026-12-05 · § Lesson 4: Build trust over time
- also: anthropic/writing/blog/safely-scaling-multi-agent-teams-with-fable-5-2.md:202-208 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § CONCLUSIONS
- also: anthropic/writing/resources/articles/building-effective-human-agent-teams.md:127-129 · Anthropic writing: resource article, published 2026-06-24, copied 2026-12-05 · § Lesson 4: Build trust over time

## `agents.long-running-harness`: How should a harness keep a long-running agent making progress across context windows?

- decides: anthropic/writing/engineering/harness-design-long-running-apps.md:67-69 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05 · § The architecture
  - conflict `agents.context-resets`: Whether a long-running coding harness needs fresh-context sessions or context resets beyond compaction.
    - Compaction isn't sufficient even for Opus 4.5; use an initializer agent plus per-session coding agents with handoff artifacts · anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:16-24 · 2025-11-26 · Anthropic writing: engineering post, published 2025-11-26, copied 2026-12-05
    - Opus 4.5 removed context anxiety; context resets dropped, one continuous session with automatic compaction · anthropic/writing/engineering/harness-design-long-running-apps.md:67-69 · 2026-03-24 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05
    - Context resets became dead weight with Opus 4.5; prune such structure · anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:146-152 · 2026-04-02 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05
    - current: With Opus 4.5 and later, run one continuous session with compaction; context resets are dead weight. Why: The later dated posts (2026-03-24, 2026-04-02) report the resets were dropped once Opus 4.5 removed the behavior they compensated for.
- decides: anthropic/writing/engineering/harness-design-long-running-apps.md:286-290 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05 · § What comes next
- decides: anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:62-66 · Anthropic writing: engineering post, published 2025-11-26, copied 2026-12-05 · § Incremental progress
- also: anthropic/writing/engineering/harness-design-long-running-apps.md:30-32 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05 · § Why naive implementations fall short
- also: anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:41-43 · Anthropic writing: engineering post, published 2025-11-26, copied 2026-12-05 · § Feature list

## `agents.managed-agents`: When should an agent run on Claude Managed Agents instead of a self-built harness?

- decides: anthropic/writing/resources/articles/building-with-claude-managed-agents.md:57-63 · Anthropic writing: resource article, published 2026-06-10, copied 2026-12-05 · § When and why to use Claude Managed Agents
- decides: anthropic/writing/resources/articles/building-with-claude-managed-agents.md:69-75 · Anthropic writing: resource article, published 2026-06-10, copied 2026-12-05 · § Building for production and scale on Managed Agents
- decides: anthropic/writing/resources/articles/building-with-claude-managed-agents.md:83-83 · Anthropic writing: resource article, published 2026-06-10, copied 2026-12-05 · § Building for production and scale on Managed Agents
- also: anthropic/writing/engineering/managed-agents.md:36-38 · Anthropic writing: engineering post, published 2026-04-08, copied 2026-12-05 · § Decouple the brain from the hands
- also: anthropic/writing/resources/articles/claude-managed-agents.md:129-131 · Anthropic writing: resource article, published 2026-04-08, copied 2026-12-05 · § Getting started

## `agents.managed-agents-features`: What do Managed Agents offer now (schedules, vaults, memory, outcomes, multiagent, self-hosted sandboxes), and at what release stage?

- decides: anthropic/writing/resources/articles/whats-new-in-claude-managed-agents.md:10-18 · Anthropic writing: resource article, published 2026-06-09, copied 2026-12-05 · § New in Claude Managed Agents: run agents on a schedule and store environment variables in vaults
- decides: anthropic/writing/resources/articles/claude-managed-agents-updates.md:10-16 · Anthropic writing: resource article, published 2026-05-19, copied 2026-12-05 · § New in Claude Managed Agents: self-hosted sandboxes and MCP tunnels
- decides: anthropic/writing/resources/articles/new-in-claude-managed-agents.md:53-55 · Anthropic writing: resource article, published 2026-05-19, copied 2026-12-05 · § Getting started
  - conflict `agents.managed-agents-multiagent-outcomes-status`: The release stage of outcomes and multiagent orchestration in Claude Managed Agents.
    - Multi-agent coordination and outcomes in research preview (request access) · anthropic/writing/resources/articles/claude-managed-agents.md:32-47 · 2026-04-08 · Anthropic writing: resource article, published 2026-04-08, copied 2026-12-05
    - Outcomes, multiagent orchestration and memory in public beta; dreaming in research preview · anthropic/writing/resources/articles/new-in-claude-managed-agents.md:53-55 · 2026-05-19 · Anthropic writing: resource article, published 2026-05-19, copied 2026-12-05
    - current: Outcomes and multiagent orchestration are in public beta. Why: The 2026-05-19 post is later and moves both features from research preview to public beta.
- also: anthropic/writing/resources/articles/whats-new-in-claude-managed-agents.md:28-34 · Anthropic writing: resource article, published 2026-06-09, copied 2026-12-05 · § Vaults: store environment variables to authenticate CLIs and other tools
- also: anthropic/writing/resources/articles/claude-managed-agents-memory.md:22-24 · Anthropic writing: resource article, published 2026-04-23, copied 2026-12-05 · § Portable memories for production-grade agents

## `agents.mcp`: What is MCP for, and when should an integration be an MCP server rather than direct API calls or a CLI?

- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:18-22 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § Direct API calls
- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:48-50 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § Build remote servers for maximum reach
- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:112-118 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § The compounding layer
- also: anthropic/writing/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation.md:36-40 · Anthropic writing: news, published 2025-12-09, copied 2026-12-05 · § Donating the Model Context Protocol
- also: anthropic/writing/news/model-context-protocol.md:14-20 · Anthropic writing: news, published 2024-11-25, copied 2026-12-05 · § Introducing the Model Context Protocol

## `agents.mcp-current`: What did the newest MCP releases add (stateless 2026-07-28 spec, Skills over MCP, Tasks, Elicitation)?

- decides: anthropic/writing/resources/articles/skills-over-mcp-tasks-and-more.md:10-16 · Anthropic writing: resource article, published 2026-11-24, copied 2026-12-05 · § MCP servers can now ship skills, run tasks, and more with Claude
- decides: anthropic/writing/resources/articles/skills-over-mcp-tasks-and-more.md:33-47 · Anthropic writing: resource article, published 2026-11-24, copied 2026-12-05 · § MCP servers can now take on long-running, interactive work with Claude
- decides: anthropic/writing/resources/articles/bringing-mcp-2026-07-28-to-claude.md:10-22 · Anthropic writing: resource article, published 2026-07-28, copied 2026-12-05 · § Bringing MCP 2026-07-28 to Claude
- also: anthropic/writing/resources/articles/skills-over-mcp-tasks-and-more.md:57-62 · Anthropic writing: resource article, published 2026-11-24, copied 2026-12-05 · § Built on stronger foundations for connecting agents in production
- also: anthropic/writing/resources/articles/bringing-mcp-2026-07-28-to-claude.md:78-90 · Anthropic writing: resource article, published 2026-07-28, copied 2026-12-05 · § ‍**Advancing MCP in Claude**‍

## `agents.memory`: What memory should an agent have, and how should it be organised and steered?

- decides: anthropic/writing/engineering/components-of-agent-memory.md:82-86 · Anthropic writing: engineering post, published 2026-11-06, copied 2026-12-05 · § Steering Claude to write memory
- decides: anthropic/writing/engineering/components-of-agent-memory.md:92-96 · Anthropic writing: engineering post, published 2026-11-06, copied 2026-12-05 · § Steering Claude to write memory
- decides: anthropic/writing/engineering/components-of-agent-memory.md:156-162 · Anthropic writing: engineering post, published 2026-11-06, copied 2026-12-05 · § Dreaming can promote notes up the memory hierarchy
- also: anthropic/writing/engineering/components-of-agent-memory.md:92-94 · Anthropic writing: engineering post, published 2026-11-06, copied 2026-12-05 · § Steering Claude to write memory
- also: anthropic/writing/resources/articles/claude-managed-agents-memory.md:16-20 · Anthropic writing: resource article, published 2026-04-23, copied 2026-12-05 · § How memory works in Claude Managed Agents

## `agents.multi-agent-research`: How did Anthropic build its multi-agent research system (orchestrator, subagents, prompts, evals)?

- decides: anthropic/writing/engineering/multi-agent-research-system.md:34-42 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Architecture overview for Research
- decides: anthropic/writing/engineering/multi-agent-research-system.md:52-56 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Prompt engineering and evaluations for research agents
- decides: anthropic/writing/engineering/multi-agent-research-system.md:65-71 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Effective evaluation of agents
- also: anthropic/writing/engineering/multi-agent-research-system.md:28-28 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Benefits of a multi-agent system
- also: anthropic/writing/engineering/multi-agent-research-system.md:79-81 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Production reliability and engineering challenges

## `agents.multi-agent-when`: When is a multi-agent system worth its cost over a single agent loop with skills and tools?

- decides: anthropic/writing/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop.md:16-24 · Anthropic writing: resource article, published 2026-10-22, copied 2026-12-05 · § Building agents: When to fold subagents into your main agent loop
- decides: anthropic/writing/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop.md:28-34 · Anthropic writing: resource article, published 2026-10-22, copied 2026-12-05 · § Building agents: When to fold subagents into your main agent loop
- decides: anthropic/writing/resources/articles/building-multi-agent-systems-when-and-how-to-use-them.md:20-22 · Anthropic writing: resource article, published 2026-01-23, copied 2026-12-05 · § What is a multi-agent system?
- also: anthropic/writing/resources/articles/building-multi-agent-systems-when-and-how-to-use-them.md:26-32 · Anthropic writing: resource article, published 2026-01-23, copied 2026-12-05 · § The case for starting with a single agent
- also: anthropic/writing/engineering/multi-agent-research-system.md:32-32 · Anthropic writing: engineering post, published 2025-06-13, copied 2026-12-05 · § Benefits of a multi-agent system

## `agents.scaling-teams-safely`: How should a large team of parallel agents be coordinated and contained safely?

- decides: anthropic/writing/blog/safely-scaling-multi-agent-teams-with-fable-5-2.md:59-65 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Collaboration
- decides: anthropic/writing/blog/safely-scaling-multi-agent-teams-with-fable-5-2.md:79-81 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § SAFETY
- decides: anthropic/writing/blog/safely-scaling-multi-agent-teams-with-fable-5-2.md:99-101 · Anthropic writing: claude.dev blog post, published 2026-11-09, copied 2026-12-05 · § Real-time monitoring
- also: anthropic/writing/blog/getting-the-most-out-of-opus-5-6.md:427-429 · Anthropic writing: claude.dev blog post, published 2026-12-21, copied 2026-12-25 · § Tell it how closely to review
- also: anthropic/writing/engineering/building-c-compiler.md:56-60 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § Running Claude in parallel
- also: anthropic/writing/engineering/building-c-compiler.md:70-74 · Anthropic writing: engineering post, published 2026-02-05, copied 2026-12-05 · § Write extremely high-quality tests

## `agents.skills-for-agents`: How do skills equip an agent for specialised work, and how should they be written?

- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:142-148 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Skills
- decides: anthropic/writing/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work.md:56-69 · Anthropic writing: resource article, published 2026-01-22, copied 2026-12-05 · § Progressive disclosure
- decides: anthropic/writing/engineering/equipping-agents-for-the-real-world-with-agent-skills.md:85-89 · Anthropic writing: engineering post, published 2025-10-16, copied 2026-12-05 · § Developing and evaluating skills
- also: anthropic/writing/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop.md:141-147 · Anthropic writing: resource article, published 2026-10-22, copied 2026-12-05 · § Skills
- also: anthropic/writing/engineering/equipping-agents-for-the-real-world-with-agent-skills.md:94-98 · Anthropic writing: engineering post, published 2025-10-16, copied 2026-12-05 · § Security considerations when using Skills

## `agents.skills-or-mcp`: Should a capability be a skill, an MCP server, or both?

- decides: anthropic/writing/resources/articles/skills-over-mcp-tasks-and-more.md:18-20 · Anthropic writing: resource article, published 2026-11-24, copied 2026-12-05 · § Ship expertise alongside tools with Skills over MCP
- decides: anthropic/writing/resources/articles/building-agents-that-reach-production-systems-with-mcp.md:92-94 · Anthropic writing: resource article, published 2026-04-22, copied 2026-12-05 · § Pairing MCP servers with skills
- decides: anthropic/writing/resources/articles/skills-explained.md:146-155 · Anthropic writing: resource article, published 2026-03-05, copied 2026-12-05 · § What is MCP?
- also: anthropic/writing/resources/articles/extending-claude-capabilities-with-skills-mcp-servers.md:58-66 · Anthropic writing: resource article, published 2025-12-19, copied 2026-12-05 · § **Where skills and MCP may overlap**‍
- also: anthropic/writing/resources/articles/extending-claude-capabilities-with-skills-mcp-servers.md:107-118 · Anthropic writing: resource article, published 2025-12-19, copied 2026-12-05 · § When to use skills vs. MCP

## `agents.start-simple`: Should an agent system start simple, add complexity only when measured, and prune harness parts as models improve?

- decides: anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:146-152 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05 · § The future of agent harness design
  - conflict `agents.context-resets`: Whether a long-running coding harness needs fresh-context sessions or context resets beyond compaction.
    - Compaction isn't sufficient even for Opus 4.5; use an initializer agent plus per-session coding agents with handoff artifacts · anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:16-24 · 2025-11-26 · Anthropic writing: engineering post, published 2025-11-26, copied 2026-12-05
    - Opus 4.5 removed context anxiety; context resets dropped, one continuous session with automatic compaction · anthropic/writing/engineering/harness-design-long-running-apps.md:67-69 · 2026-03-24 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05
    - Context resets became dead weight with Opus 4.5; prune such structure · anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:146-152 · 2026-04-02 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05
    - current: With Opus 4.5 and later, run one continuous session with compaction; context resets are dead weight. Why: The later dated posts (2026-03-24, 2026-04-02) report the resets were dropped once Opus 4.5 removed the behavior they compensated for.
- decides: anthropic/writing/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them.md:140-144 · Anthropic writing: resource article, published 2026-03-05, copied 2026-12-05 · § Choosing the right workflow pattern
- also: anthropic/writing/engineering/building-effective-agents.md:29-31 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05 · § When (and when not) to use agents
- also: anthropic/writing/engineering/building-effective-agents.md:175-181 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05 · § Combining and customizing these patterns

## `agents.tool-design`: How should tools for an agent be designed, described and pruned?

- decides: anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:76-86 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05 · § Then: Give Claude examples
  - conflict `agents.examples-in-prompts`: Whether to give Claude examples (few-shot, example usage in tool definitions) in an agent's prompt and tool descriptions.
    - A good tool definition often includes example usage · anthropic/writing/engineering/building-effective-agents.md:229-231 · 2024-12-19 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05
    - Few-shot examples: a best practice we continue to strongly advise (diverse, canonical examples) · anthropic/writing/engineering/effective-context-engineering-for-ai-agents.md:64-64 · 2025-09-29 · Anthropic writing: engineering post, published 2025-09-29, copied 2026-12-05
    - With the newest models, examples constrain Claude; design interfaces instead of giving examples · anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:76-86 · 2026-07-24 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05
    - current: For Claude 5 generation models, prefer expressive tool/parameter design and short descriptions over examples. Why: The 2026-07-24 post is the latest and explicitly lists "give Claude examples" as a former rule replaced by "design interfaces" for the newest models.
- decides: anthropic/writing/blog/seeing-like-an-agent.md:84-88 · Anthropic writing: claude.dev blog post, published 2026-04-10, copied 2026-12-05 · § Updating with capabilities: tasks & todos
- decides: anthropic/writing/blog/seeing-like-an-agent.md:108-110 · Anthropic writing: claude.dev blog post, published 2026-04-10, copied 2026-12-05 · § PROGRESSIVE DISCLOSURE: THE CLAUDE CODE GUIDE AGENT
- also: anthropic/writing/engineering/writing-tools-for-agents.md:128-136 · Anthropic writing: engineering post, published 2025-09-11, copied 2026-12-05 · § Choosing the right tools for agents
- also: anthropic/writing/engineering/writing-tools-for-agents.md:189-195 · Anthropic writing: engineering post, published 2025-09-11, copied 2026-12-05 · § Optimizing tool responses for token efficiency

## `agents.trustworthy-agents`: How should an agent stay safe and under human control (approvals, auto mode, containment)?

- decides: anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:22-22 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05 · § Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans
  - conflict `runtime.permission-default`: The default permission behavior of Claude Code (ask before each modifying action vs auto mode).
    - Read-only by default; must ask human approval before actions that modify code or systems · anthropic/writing/news/our-framework-for-developing-safe-and-trustworthy-agents.md:26-30 · 2025-08-04 · Anthropic writing: news, published 2025-08-04, copied 2026-12-05
    - Auto mode is the default for new sessions on Pro, Max and Team plans; a classifier reviews each tool call instead of prompts · anthropic/writing/resources/articles/auto-mode-default-in-claude-code.md:12-22 · 2026-08-07 · Anthropic writing: resource article, published 2026-08-07, copied 2026-12-05
    - current: Auto mode is the default for new Claude Code sessions on Pro, Max, Ultra and Team plans (opt-in on Enterprise and cloud platforms at publication). Why: The 2026-08-07 post (updated 2026-10-22) is the later one and announces the change of default.
- decides: anthropic/writing/engineering/how-we-contain-claude.md:194-198 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Summary
- decides: anthropic/writing/engineering/how-we-contain-claude.md:200-200 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Summary
- also: anthropic/writing/engineering/how-we-contain-claude.md:42-44 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Three types of risk, three components of defense
- also: anthropic/writing/news/our-framework-for-developing-safe-and-trustworthy-agents.md:26-30 · Anthropic writing: news, published 2025-08-04, copied 2026-12-05 · § Keeping humans in control while enabling agent autonomy
  - conflict `runtime.permission-default`: as above

## `agents.workflow-or-agent`: Should a task be a fixed workflow or an autonomous agent, and which workflow pattern (sequential, parallel, evaluator-optimizer) fits?

- decides: anthropic/writing/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them.md:30-38 · Anthropic writing: resource article, published 2026-03-05, copied 2026-12-05 · § Understanding workflows vs. autonomous agents
- decides: anthropic/writing/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them.md:140-152 · Anthropic writing: resource article, published 2026-03-05, copied 2026-12-05 · § Choosing the right workflow pattern
- also: anthropic/writing/engineering/building-effective-agents.md:29-33 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05 · § When (and when not) to use agents
- also: anthropic/writing/engineering/building-effective-agents.md:160-162 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05 · § Agents

## Conflict `agents.context-resets`: Whether a long-running coding harness needs fresh-context sessions or context resets beyond compaction.

- Compaction isn't sufficient even for Opus 4.5; use an initializer agent plus per-session coding agents with handoff artifacts · anthropic/writing/engineering/effective-harnesses-for-long-running-agents.md:16-24 · 2025-11-26 · Anthropic writing: engineering post, published 2025-11-26, copied 2026-12-05
- Opus 4.5 removed context anxiety; context resets dropped, one continuous session with automatic compaction · anthropic/writing/engineering/harness-design-long-running-apps.md:67-69 · 2026-03-24 · Anthropic writing: engineering post, published 2026-03-24, copied 2026-12-05
- Context resets became dead weight with Opus 4.5; prune such structure · anthropic/writing/resources/articles/harnessing-claudes-intelligence.md:146-152 · 2026-04-02 · Anthropic writing: resource article, published 2026-04-02, copied 2026-12-05
- current: With Opus 4.5 and later, run one continuous session with compaction; context resets are dead weight. Why: The later dated posts (2026-03-24, 2026-04-02) report the resets were dropped once Opus 4.5 removed the behavior they compensated for.

## Conflict `agents.examples-in-prompts`: Whether to give Claude examples (few-shot, example usage in tool definitions) in an agent's prompt and tool descriptions.

- A good tool definition often includes example usage · anthropic/writing/engineering/building-effective-agents.md:229-231 · 2024-12-19 · Anthropic writing: engineering post, published 2024-12-19, copied 2026-12-05
- Few-shot examples: a best practice we continue to strongly advise (diverse, canonical examples) · anthropic/writing/engineering/effective-context-engineering-for-ai-agents.md:64-64 · 2025-09-29 · Anthropic writing: engineering post, published 2025-09-29, copied 2026-12-05
- With the newest models, examples constrain Claude; design interfaces instead of giving examples · anthropic/writing/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models.md:76-86 · 2026-07-24 · Anthropic writing: claude.dev blog post, published 2026-07-24, copied 2026-12-05
- current: For Claude 5 generation models, prefer expressive tool/parameter design and short descriptions over examples. Why: The 2026-07-24 post is the latest and explicitly lists "give Claude examples" as a former rule replaced by "design interfaces" for the newest models.

## Conflict `agents.managed-agents-multiagent-outcomes-status`: The release stage of outcomes and multiagent orchestration in Claude Managed Agents.

- Multi-agent coordination and outcomes in research preview (request access) · anthropic/writing/resources/articles/claude-managed-agents.md:32-47 · 2026-04-08 · Anthropic writing: resource article, published 2026-04-08, copied 2026-12-05
- Outcomes, multiagent orchestration and memory in public beta; dreaming in research preview · anthropic/writing/resources/articles/new-in-claude-managed-agents.md:53-55 · 2026-05-19 · Anthropic writing: resource article, published 2026-05-19, copied 2026-12-05
- current: Outcomes and multiagent orchestration are in public beta. Why: The 2026-05-19 post is later and moves both features from research preview to public beta.
