---
title: "Feature Specs (Kiro Docs)"
source_url: "https://kiro.dev/docs/specs/feature-specs/"
publisher: "Kiro (AWS)"
date_published: "not shown on the page"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; site navigation, footer and contents sidebar removed; nothing rewritten. Fetched with Scrapling extract get --ai-targeted."
---

Feature Specs
=============

Feature Specs provide a structured approach to building new features, guiding you through requirements gathering, technical design, and implementation planning. Depending on your starting point, whether you have clear user requirements or a technical design in mind, you can choose between two workflow variants that adapt to your development process.

Key Benefits
------------

**Structured approach** - Clear phases guide you from idea to implementation

**Flexibility** - Choose the workflow that matches your starting point

**Documentation** - Automatic generation of requirements and design docs

**Tracking** - Monitor progress across discrete implementation tasks

**Collaboration** - Shared artifacts for product and engineering alignment

When to Use Feature Specs
-------------------------

**Best for:**

* Complex features requiring structured planning
* Features with multiple implementation tasks
* Projects needing documentation for team collaboration
* Features where requirements or design need iteration

**Not ideal for:**

* Bug fixes (use Bugfix Specs instead)
* Exploratory coding without clear goals

Workflow Variants
-----------------

Feature Specs support two workflow variants to accommodate different development scenarios. Choose the workflow that best matches your starting point and project constraints.

### Requirements-First

Start with the behavior of the system you want to create, captured as requirements, then generate technical design and implementation tasks.

Loading diagram...

**When to use:**

* You know the behavior of the system you want to build
* Architecture is flexible and can be designed to meet needs
* Building product features driven by customer feedback
* Starting a greenfield project without technical constraints
* Working in a product-led organization

**Flow:** Requirements → Design → Tasks

### Design-First

Start with technical design (architecture or low-level design), then derive feasible requirements and implementation tasks.

Loading diagram...

**When to use:**

* You have an architecture in mind (high-level design)
* You want to start with implementation behavior through pseudocode and algorithms (low-level design)
* System must meet strict non-functional requirements (latency, throughput, compliance)
* Porting design documents from other tools into Kiro
* Exploring technical feasibility before committing to scope

**Flow:** Design → Requirements → Tasks

### Quick Comparison

|  | Requirements-First | Design-First |
| --- | --- | --- |
| **Start with** | System behavior, captured as requirements | Technical design, architecture or pseudocode |
| **Generate** | Design from requirements | Requirements from design |
| **Best for** | Product-driven development | Technically-constrained or design-driven projects |
| **Ensures** | Desired behavior is specified | Technical feasibility |
| **Flexibility** | Implementation can adapt | Requirements can adapt |

**Tip**

For well-understood features where you trust Kiro's output, **[Quick Spec](/docs/specs/quick-spec/)** runs all three phases automatically without approval gates between them. You answer clarifying questions up front and land directly on the task list.

Requirements with EARS Notation
-------------------------------

The `requirements.md` file uses EARS (Easy Approach to Requirements Syntax) notation to provide structured, testable requirements. Each requirement follows this pattern:

```
WHEN [condition/event]
THE SYSTEM SHALL [expected behavior]
```

For example:

```
WHEN a user submits a form with invalid data
THE SYSTEM SHALL display validation errors next to the relevant fields
```

This structured approach offers several benefits:

* **Clarity**: Requirements are unambiguous and easy to understand
* **Testability**: Each requirement can be directly translated into test cases
* **Traceability**: Individual requirements can be tracked through implementation
* **Completeness**: The format encourages thinking through all conditions and behaviors

Analyzing requirements before design
------------------------------------

Before moving from requirements to design, you can ask Kiro to analyze your requirements for logical inconsistencies, ambiguities, conflicting constraints, and gaps. Select **Analyze Requirements** from the chat options or the Continue dropdown in the editor after requirements are generated.

[Learn more about Analyze Requirements →](/docs/specs/analyze-requirements/)

Design Documentation
--------------------

[](/videos/specs-design.mp4?h=cf23ad47)

The `design.md` file documents technical architecture, sequence diagrams, and implementation considerations. It captures the big picture of how the system will work, including components and their interactions.

Loading diagram...

Getting Started
---------------

Feature Specs start like any other spec - see [Getting started](/docs/specs/#getting-started) for the per-surface steps. When Kiro asks for your intent, choose **Feature**, then pick your workflow: **Requirements-First** or **Design-First**. For well-understood features where you don't need approval gates between phases, select **[Quick Spec](/docs/specs/quick-spec/)** instead.

You can also set a default workflow in your Kiro settings to skip the selection step.

Learn More
----------

[Best Practices

Tips for effective Feature Spec usage](/docs/specs/best-practices/)

Page updated: August 4, 2026

[Specs](/docs/specs/)

[Requirements-First](/docs/specs/feature-specs/requirements-first/)

Copy page[View as Markdown](/docs/specs/feature-specs.md)

---

Loading image...![Kiro](/images/kiro-wordmark.png?h=0ad65a93)

Product
-------

* [About Kiro](/about/)
* [Agents](/agents/)
* [IDE](/ide/)
* [CLI](/cli/)
* [Web](/web/)
* [Mobile](/mobile/)
* [Crew](/crew/)
* [Pricing](/pricing/)
* [Downloads](/downloads/)

For
---

* [Enterprise](/enterprise/)
* [Startups](/startups/)
* [Students](/students/)

Community
---------

* [Overview](/community/)
* [Ambassadors](/ambassadors/)
* [Case studies](/case-studies/)
* [Discord](/discord/)
* [Events](/events/)
* [Registry](/registry/)
* [Shop](https://shop.kiro.dev)
* [Showcase](/showcase/)
* [Stories](/stories/)

Resources
---------

* [Docs](/docs/)
* [Blog](/blog/)
* [Changelog](/changelog/)
* [FAQs](/faq/)
* [Videos](/videos/)
* [Support](/support/)

Social
------

English
