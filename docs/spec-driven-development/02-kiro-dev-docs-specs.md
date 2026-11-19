---
title: "Specs - Kiro Docs"
source_url: "https://kiro.dev/docs/specs/"
publisher: "Kiro (AWS)"
date_published: "not shown on the page; the page shows 'Page updated: November 12, 2026'"
date_copied: "2026-11-16"
raw_source: "sources/spec-driven-development/02-kiro-dev-docs-specs.html"
note: "Publisher's text of the page body only; site navigation, footer and empty video links removed; nothing rewritten."
---

Specs
=====

What are specs?
---------------

Specs or specifications are structured artifacts that formalize the development process for features and bug fixes in your application. They provide a systematic approach to transform high-level ideas into detailed implementation plans with clear tracking and accountability.

| Capability | IDE | CLI | Web | Mobile |
| --- | --- | --- | --- | --- |
| Feature Specs | ✓ | ✓ | ✓ | ✓ |
| Bugfix Specs | ✓ | ✓ | ✓ | ✓ |
| Quick Spec | ✓ | ✓ | ✓ | ✓ |
| Parallel task execution | ✓ | ✓ | ✓ | ✓ |
| [Analyze Requirements](/docs/specs/analyze-requirements/) | ✓ | ✓ | — | — |
| [Correctness](/docs/specs/correctness/) (property-based testing) | ✓ | — | — | — |

On Mobile, the spec view shows `requirements.md`, `design.md`, and `tasks.md`. To read a Bugfix Spec's `bugfix.md`, use Kiro Web or ask the agent in the session.

With Kiro's specs, you can:

* **Break down requirements** into user stories with acceptance criteria
* **Build design docs** with sequence diagrams and architecture plans
* **Track implementation progress** across discrete tasks
* **Collaborate effectively** between product and engineering teams

Core Structure
--------------

Every spec generates three key files that form the foundation of your specification:

* **requirements.md** (or **bugfix.md**) - Captures user stories, acceptance criteria, or bug analysis in structured notation
* **design.md** - Documents technical architecture, sequence diagrams, and implementation considerations
* **tasks.md** - Provides a detailed implementation plan with discrete, trackable tasks

Loading diagram...

Three-Phase Workflow
--------------------

All specs follow a three-phase workflow that transforms your idea into executable implementation:

**Requirements or Bug Analysis** - Define what needs to be built or fixed

* Feature Specs: User stories and acceptance criteria in `requirements.md`
* Bugfix Specs: Bug analysis with current/expected/unchanged behavior in `bugfix.md`

**Design** - Create technical architecture and implementation approach in `design.md`

* System architecture and component design
* Sequence diagrams and data flow
* Error handling and testing strategy

**Tasks** - Generate discrete, executable implementation tasks in `tasks.md`

* Trackable tasks with clear outcomes
* Real-time status updates as you implement
* Run tasks individually or all at once

Task Execution
--------------

IDECLIWeb

Kiro provides a task execution interface for `tasks.md` files that displays real-time status updates. Tasks are updated as in-progress or completed, allowing you to efficiently track implementation progress.

### Running tasks in parallel

When you run all tasks on a spec, Kiro analyzes your task list, figures out which tasks depend on each other, and runs independent tasks concurrently. For most feature specs, this cuts execution time significantly without any setup.

Kiro builds a **dependency graph** of the tasks in your `tasks.md` and groups independent tasks into **waves**:

* **Wave 1** - all tasks with no dependencies. These run concurrently.
* **Wave 2** - all tasks whose dependencies were satisfied by Wave 1. These run concurrently.
* **Wave N** - continues until all tasks are complete.

Waves execute sequentially; tasks within a wave execute concurrently.

Types of Specs
--------------

Kiro supports two types of specs to match your development needs:

### Feature Specs

For building new features and capabilities in your application. Feature Specs guide you through requirements gathering, technical design, and implementation planning with two workflow variants: Requirements-First and Design-First. For well-understood features, you can also use [Quick Spec](/docs/specs/quick-spec/) to auto-generate all three artifacts without approval gates.

[Learn more about Feature Specs →](/docs/specs/feature-specs/)

### Bugfix Specs

For systematically diagnosing and fixing bugs with surgical precision while preventing regressions. Bugfix Specs help you identify root causes, design fixes, and validate that nothing else breaks.

[Learn more about Bugfix Specs →](/docs/specs/bugfix-specs/)

Getting Started
---------------

IDECLIWeb

1. From the Kiro pane, click the `+` button under **Specs**. Alternatively, choose **Spec** from the chat pane.
2. Kiro will ask if you are developing a Feature or fixing a Bug
   * If you choose Feature, describe your feature and choose your workflow: **Requirements-First** or **Design-First**
   * If you choose Bug, describe your bug
3. As you move through each phase, select the floating **Review** button on requirements, design, bugfix, or behavior documents. It opens [Markdown Review](/docs/ide/editor/markdown-review/), where you can comment on exact passages and send your comments to Kiro at once.
4. Follow the workflow through each phase to implementation

Learn more
----------

Go deeper into Kiro's Spec system with these guides:

[Feature Specs

Build new features with structured workflows.](/docs/specs/feature-specs/)

[Quick Spec

Generate requirements, design, and tasks in one pass without approval gates.](/docs/specs/quick-spec/)

[Analyze Requirements

Catch inconsistencies, ambiguities, and gaps in your requirements before design.](/docs/specs/analyze-requirements/)

[Bugfix Specs

Fix bugs surgically while preventing regressions.](/docs/specs/bugfix-specs/)

[Best Practices

FAQs on best practices when working with specs.](/docs/specs/best-practices/)

Page updated: November 12, 2026
