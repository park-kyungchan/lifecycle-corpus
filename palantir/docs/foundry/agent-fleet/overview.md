---
title: "Documentation | Agent Fleet > Overview"
source_url: "https://www.palantir.com/docs/foundry/agent-fleet/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Agent Fleet

<a id="boardroom"></a>

:::callout{theme="neutral" title="Beta"}
Agent Fleet is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

Agent Fleet (formerly known as Boardroom) coordinates teams of AI agents to help you complete work across Foundry and/or Gotham. Each fleet is a place where you can collaborate over text or voice with a "director" agent and configurable subject matter expert agents. A fleet's agents can search and query your Ontology, execute code, analyze data, create visualizations, and produce creations such as documents and presentations.

You can customize each agent's instructions, model, tools, and context. Agent memories and reusable skills help the team retain useful knowledge across workflows. Agent Fleet stores team sessions and generated creations in the Ontology.

## Aviation engineering example

An aviation engineering fleet can bring together subject matter experts in manufacturing, engineering design, quality, supply chain, and individual aircraft parts or subsystems. To configure a fleet, you can give each agent instructions, Ontology context, and tools relevant to its area of expertise.

For example, you might ask your team of aviation engineering agents - in an interactive real-time voice conversation - to investigate how a component design change could affect production. The design agent can assess the change, the manufacturing agent can review production constraints, the quality agent can identify inspection needs, and the supply chain agent can evaluate parts availability. A component specialist can contribute detailed knowledge of the affected part, and the director agent can synthesize their findings into a recommendation for action.

![The Aviation Engineering Team fleet homepage shows recent sessions, collaboration modes, and creation workflows.](/docs/resources/foundry/agent-fleet/boardroom-aviation-engineering-overview.png)

<a id="boardroom-modes"></a>

## Agent Fleet modes

Use Agent Fleet to collaborate with agents and accomplish work together:

* [Chat](/docs/foundry/agent-fleet/modes/#chat): Work with the agent team in an interactive conversation, analyze Ontology data, run code, and generate downloadable creations.
* [Meetings](/docs/foundry/agent-fleet/modes/#meetings): Record a meeting and task agents from speech in real time.
* [Documents](/docs/foundry/agent-fleet/modes/#documents): Coordinate research, drafting, and review to produce editable documents with citations.
* [Slide decks](/docs/foundry/agent-fleet/modes/#slide-decks): Create presentations grounded in Ontology data, using a saved template or an uploaded PPTX file.
* [Plans](/docs/foundry/agent-fleet/modes/#plans): Task an agent team with investigating a situation and creating a course of action, then iteratively improve the plans with feedback and critiques from an adversary team.

Use [agent configuration](/docs/foundry/agent-fleet/configure-a-fleet/) to set shared context and tools, then customize individual agents and their delegation responsibilities. Add [skills and templates](/docs/foundry/agent-fleet/skills-and-templates/) to reuse workflow instructions and formats for creations across tasks.

## Requirements

Before you use Agent Fleet:

* [Install](/docs/foundry/marketplace/foundry-products/#install-foundry-products) the Mindkit ontology Foundry product in your primary Ontology. Contact Palantir Support if you need help with the installation.
* [Enable AIP](/docs/foundry/aip/enable-aip-features/) and ensure that you can access Agent Fleet.

To get started, [create a fleet](/docs/foundry/agent-fleet/create-a-fleet/) and choose a [mode](/docs/foundry/agent-fleet/modes/) for your workflow.

## Data storage and security

Agent Fleet stores its data in the Ontology, where object security policies control access to fleets and their related objects. You can use these objects in your own applications. Learn more about [data storage and security](/docs/foundry/agent-fleet/configure-a-fleet/#data-storage-and-security) before configuring access for your team.

<a id="embed-a-boardroom"></a>

## Embed a fleet

You can embed a fleet in another Foundry application, such as a Workshop module, by using an [iframe widget](/docs/foundry/workshop-widgets/iframe/). By default, the embedded fleet includes its own sidebar, and the **Back** button in the sidebar returns users to the Agent Fleet homepage. To keep users in your application's workflow, add one of the following URL parameters to the fleet URL:

* `hideSidebar=true`: Hides the fleet sidebar, including the **Back** button and the navigation between modes. To also hide the Foundry sidebar, add `embedded=true`.
* `embedded-chat-only=true`: Hides the fleet sidebar and header in **Chat** mode.
