---
title: "Agent Manager"
source_url: "https://www.palantir.com/docs/foundry/agent-manager/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; site navigation, sidebar, footer, previous/next links and the contents list removed; nothing rewritten. Fetched with Scrapling extract get --ai-targeted."
---

# Agent Manager

Agent Manager
=============

Agent Manager is where you find, run, and monitor agents built on the [Agent Stack](/docs/foundry/aip/agent-stack/). Start a session, contribute to ongoing work, or inspect an agent’s activity across applications to understand its behavior. Agent Manager supports agents built with Agent Builder, Palantir’s Agent SDK, and third-party SDK integrations.

![The Agent page shows agent information, metadata, an option to start a session, and a source-code preview.](/docs/resources/foundry/agent-manager/agent-page.png)

Capabilities
------------

With Agent Manager, you can:

* **Find and inspect agents:** Browse agents you can access, review their published versions and metadata, and inspect source code when available.
* **Start and interact with sessions:** Create a session with a published agent version and provide its required inputs. Send messages or other supported events to continue the interaction, or cancel an active session when it is no longer needed.
* **Monitor sessions across applications:** View every session started with the agent. Filter an agent's sessions by version or originating resource.
* **Investigate agent behavior:** Inspect context items and event details, examine the session's context and agent state at earlier points in its history, and review available traces and logs.

![The Agent Manager sessions list shows search and filters above rows with version and origin details.](/docs/resources/foundry/agent-manager/session-list.png)

Agent Manager is a monitoring hub for published agents. To edit an agent, Agent Manager provides links to open the agent in its respective authoring tool.

Access and permissions
----------------------

Published agents are Compass resources. Access is governed by [role grants](/docs/foundry/security/projects-and-roles/#roles), including those inherited from the containing project, and applicable [mandatory controls](/docs/foundry/security/access-control-propagation/#mandatory-controls), such as organizations and markings.

Access to an agent does not automatically grant access to every session. To view a session, you must satisfy both its mandatory and discretionary access requirements.
