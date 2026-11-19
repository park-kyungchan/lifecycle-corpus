---
title: "Additional Anthropic Engineering & SDLC Resources (Cross-Workspace Index)"
source_url: "local://workspace-strategy-reassessment-20261109"
summary: "Pointer and summary index of additional Anthropic engineering articles and Claude Code documentation available in sibling workspace directories (intent/READING-SDLC-SOURCES.md and integration-review-6-20261114/sources/)."
---

# Additional Anthropic Engineering & SDLC Resources

Beyond the 10 core Anthropic sources (`01`–`10`) and the fetched sibling chapters/lessons in `docs/anthropic/extra/`, two sibling workspace directories hold directly relevant Anthropic primary sources:

## 1. `intent/READING-SDLC-SOURCES.md`
Path: `/home/palantirkc/work/workspace-strategy-reassessment-20261109/intent/READING-SDLC-SOURCES.md`

Key Anthropic takeaways recorded there (beyond `01` and `02` in this directory):
- **"Which Claude model should you build with?"** (`claude.dev` blog, 2026-11-09):
  - Escalation order when a model is not good enough: (1) give it a way to verify its own work, (2) raise effort one level, (3) move to the next model up at *lower* effort.
  - "Run at low, re-run failures at high" passed ~97% for ~$0.17/task vs 95.3% for ~$0.29/task at `high` throughout when outcomes can be checked automatically.
  - Mixing: keep the expensive model's context for decisions and let cheaper subagents do verbose reading; switch models at a break with a short written plan rather than mid-session (avoids paying cache write for the whole conversation).

## 2. `integration-review-6-20261114/sources/`
Path: `/home/palantirkc/work/workspace-strategy-reassessment-20261109/integration-review-6-20261114/sources/`

Contains fetched HTML and extracted text for 23 Anthropic Engineering blog posts and Claude Code documentation pages:
- **Claude Code Docs:** `docs-agent-teams`, `docs-costs`, `docs-headless`, `docs-hooks`, `docs-memory`, `docs-permission-modes`, `docs-skills`, `docs-sub-agents`
- **Anthropic Engineering Blog:**
  - `eng-effective-harnesses-for-long-running-agents`
  - `eng-harness-design-long-running-apps`
  - `eng-effective-context-engineering-for-ai-agents`
  - `eng-equipping-agents-for-the-real-world-with-agent-skills`
  - `eng-demystifying-evals-for-ai-agents`
  - `eng-components-of-agent-memory`
  - `eng-claude-code-auto-mode`
  - `eng-claude-code-sandboxing`
  - `eng-how-we-contain-claude`
  - `eng-managed-agents`
  - `eng-building-c-compiler`
  - `eng-redesigning-source-control`
  - `eng-april-23-postmortem`
