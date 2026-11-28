---
title: "Agent SDK"
source_url: "https://www.palantir.com/docs/foundry/agent-sdk/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; site navigation, sidebar, footer, previous/next links and the contents list removed; nothing rewritten. Fetched with Scrapling extract get --ai-targeted."
---

# Agent SDK

Agent SDK
=========

The Palantir Agent SDK is a pro-code way to build agents on the Agent Stack. The Agent SDK lets you define an agent in TypeScript and publish it as a Foundry resource.

Specifically, the Agent SDK is an advanced agent harness that is optimized for building agents with custom observability interfaces, human-in-the-loop interactions, embedded deterministic logic, and more. The harness is model agnostic and supports calling open-source or sovereign models.

Benefits of the Agent SDK
-------------------------

Writing an agent in code using the Agent SDK provides the following benefits:

* Agents can be built with a simple API that includes system prompt and tools.
* Agents can react to external events as they run in a first-class way.
* Agent runtimes can be customized through features such as custom [context items](/docs/foundry/aip/agent-stack/#context-items), [events](/docs/foundry/aip/agent-stack/#events-and-state-transitions), and [effects](/docs/foundry/agent-sdk/advanced-customization/#custom-effects).
* Agents can be model and harness agnostic.

Next steps
----------

To begin, use the [getting started guide](/docs/foundry/agent-sdk/getting-started/) to create and publish an agent.
