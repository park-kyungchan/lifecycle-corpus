---
title: "Documentation | Pro-code agents > Use cases for pro-code agents"
source_url: "https://www.palantir.com/docs/foundry/agents/use-cases/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Use cases for pro-code agents

Pro-code agents combine a large language model with the [Ontology SDK (OSDK)](/docs/foundry/ontology-sdk/overview/), [Ontology MCP (OMCP)](/docs/foundry/ontology-mcp/overview/), and [Palantir MCP](/docs/foundry/palantir-mcp/overview/) to read data, reason about it, and act across the platform. The patterns and examples below describe common ways to use pro-code agents.

Before choosing a pattern, define the agent's purpose, the minimum data and tools it needs, and which outputs or actions require human review. Make these privacy and civil liberties decisions during use-case planning because data access and automation behavior become harder to change after implementation. Review [privacy and civil liberties in practice](/docs/foundry/privacy-civil-liberties/pcl-in-practice/) for guidance on proportionality, access, and human oversight.

## Ontology data agents

A change in the Ontology triggers the pro-code agent, which then reads the relevant objects through OSDK or OMCP. The agent reasons about the data with the model and writes results back to the Ontology. This pattern works well when triggered from [Automate](/docs/foundry/automate/overview/) when objects change.

### Example: Claims dispute agent

A claim is declined, which triggers the pro-code agent. The agent reads the claim and its decline reason through the Ontology. It uses the model to explain the decline and how the customer can remediate it, then writes the explanation and recommended next steps back to the claim object. This helps customers understand and resolve declines faster, saving time and cost.

## Platform resource agents

A platform event triggers these pro-code agents, which use Palantir MCP to inspect and modify resources such as code repositories and transforms. The agent reasons about what to change with the model, then applies the change on the platform.

### Example: Build-fixing agent

A build failure event triggers the pro-code agent. The agent finds the transform repository that owns the failing build and uses [Palantir MCP](/docs/foundry/palantir-mcp/overview/) to read the build logs. It uses the model to determine the cause of failure, writes a fix in the repository, and tests it. The agent finishes by submitting a pull request for the developer to review.

## Migration agents

Migration agents combine the [Ontology data agents](#ontology-data-agents) and [platform resource agents](#platform-resource-agents) patterns to migrate a legacy system into Foundry. Legacy source code is first ingested into the Ontology. The agent uses OSDK and OMCP to understand the existing functionality, then uses Palantir MCP to build the Foundry resources that replicate the legacy logic in a modern system.

### Example: Legacy migration agent

Source code from a legacy system is ingested as Ontology objects. The pro-code agent reads and reasons about the existing logic through OSDK and OMCP. It then uses Palantir MCP to generate the transforms, functions, and ontology resources that reproduce that logic in Foundry.

## Next steps

* [Build a pro-code agent for one of the common use case patterns.](/docs/foundry/agents/create-agent/)
* Understand how pro-code agents read and write through the Ontology and the platform by reviewing our documentation on [scoped permissions](/docs/foundry/agents/scoped-permissions/) and [agent templates](/docs/foundry/agents/agent-templates/).
