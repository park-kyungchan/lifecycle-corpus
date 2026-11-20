---
title: "Spec-driven development (Technology Radar blip)"
source_url: "https://www.thoughtworks.com/radar/techniques/spec-driven-development"
publisher: "Thoughtworks (Technology Radar)"
date_published: "Nov 05, 2025 (as the page states; Nov 2025, Assess)"
date_copied: "2026-11-20"
note: "Publisher text of the blip only; site navigation, download and footer blocks removed; nothing rewritten. Fetched with Scrapling extract get --ai-targeted."
---

# Spec-driven development

Published: Nov 05, 2025 — Nov 2025 — Assess

**[Spec-driven development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)** is an emerging approach to AI-assisted coding workflows. While the term's definition is still evolving, it generally refers to workflows that begin with a structured functional specification, then proceed through multiple steps to break it down into smaller pieces, solutions and tasks. The specification can take many forms: a single document, a set of documents or structured artifacts that capture different functional aspects.

We’ve seen many developers adopt this style (and have one of our own that we’re sharing internally at Thoughtworks). Three tools in particular have recently explored distinct interpretations of spec-driven development. Amazon's [Kiro](https://kiro.dev/) guides users through three workflow stages — requirements, design and tasks creation. [GitHub's spec-kit](https://github.com/github/spec-kit) follows a similar three-step process but adds richer orchestration, configurable prompts and a “constitution” defining immutable principles that must always be followed. [Tessl Framework](https://tessl.io/) (still in private beta as of September 2025) takes a more radical approach in which the specification itself becomes the maintained artifact, rather than the code.

We find this space fascinating, though the workflows remain elaborate and opinionated. These tools behave very differently depending on task size and type; some generate lengthy spec files that are hard to review, and when they produce PRDs or user stories, it's sometimes unclear who their intended user is. We may be relearning a [bitter lesson](https://en.wikipedia.org/wiki/Bitter_lesson) — that handcrafting detailed rules for AI ultimately doesn’t scale.

![]()
