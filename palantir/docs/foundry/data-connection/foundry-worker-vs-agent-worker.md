---
title: "Documentation | Data Connection > Foundry worker vs. agent worker"
source_url: "https://www.palantir.com/docs/foundry/data-connection/foundry-worker-vs-agent-worker/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Foundry worker vs. agent worker

:::callout{theme="warning" title="Legacy"}
Agent worker is in the [legacy](/docs/foundry/platform-overview/development-life-cycle/) phase of development. Foundry worker is the recommended way to run all data connection sources. This page explains why, and answers common questions about moving off agent worker.
:::

## Context

Agent worker was the original way Data Connection sources ran in Foundry: capabilities executed on a customer-managed [agent](/docs/foundry/data-connection/core-concepts/#agents) host inside the customer network. [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) is the recommended option for all sources today: capabilities run in Foundry's containerized, scalable job execution environment. Agents now act only as network proxies via [agent proxy egress policies](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies); they no longer execute capabilities.

See [architecture diagrams](/docs/foundry/data-connection/architecture/) for how each connection type fits together, and [core concepts](/docs/foundry/data-connection/core-concepts/#workers) for definitions.

## Benefits of Foundry worker

### Scalability and isolation

Foundry worker runs each capability in its own container, sized to the job. Jobs no longer compete for the agent's shared JVM heap, and a long-running sync no longer blocks short jobs from running in parallel. Compute scales independently per job, rather than being bounded by the capacity of a single agent host.

### Stability and release cadence

Foundry worker runs in Foundry's managed compute environment and is updated continuously alongside the rest of the platform. Agent worker runs on customer-managed hosts and can only upgrade during the agent's [maintenance window](/docs/foundry/data-connection/agent-configuration-reference/#automatic-upgrade-windows), typically once a week. Bug fixes and improvements therefore take longer to reach the agent. Agent worker is also exposed to host-level issues (resource exhaustion, OS or JVM problems, scheduled downtime); see [agent troubleshooting](/docs/foundry/data-connection/agents-troubleshooting/) for the common failure modes. Foundry worker avoids these by removing the customer-managed runtime from the path.

### Access to all capabilities and new development

[Virtual tables](/docs/foundry/data-integration/virtual-tables/), [virtual media](/docs/foundry/media-sets-advanced-formats/virtual-media-sets/), [using sources in code](/docs/foundry/data-connection/core-concepts/#use-in-code) from [external transforms](/docs/foundry/data-connection/external-transforms/), [external functions](/docs/foundry/data-connection/external-functions/) and [compute modules](/docs/foundry/compute-modules/overview/), and several capabilities added in recent years do not run on agent worker. New capabilities and ongoing feature development target Foundry worker only.

### Lower operational burden

Foundry worker removes the need to tune the agent JVM heap, plan agent host capacity, and monitor the agent process at the OS level. When agents remain in the picture, they act only as a network proxy via [agent proxy](/docs/foundry/data-connection/architecture/#foundry-worker-with-agent-proxy-policy) — a much smaller operational footprint than running compute on the agent.

### Cleaner credential lifecycle

Foundry manages source credentials centrally instead of tying them to a specific agent. Reassigning agents to a source no longer requires re-entering secrets. Re-provisioning an agent host does not invalidate credentials.

## Common questions

### Is Foundry worker as secure as agent worker?

Yes. Foundry stores source credentials encrypted at rest and in transit in both models. The only material difference is where the encryption key for source credentials lives: on disk on the agent host (agent worker) or securely managed inside Foundry (Foundry worker). With [agent proxy](/docs/foundry/data-connection/architecture/#foundry-worker-with-agent-proxy-policy), network connectivity to your source systems remains outbound-only, initiated from the agent inside your network. This matches the agent worker model.

### Is Foundry worker as performant as agent worker?

Yes. Containerized jobs do not compete for a single agent's heap and can scale per job.

### Does this change my network connectivity model?

No. With [agent proxy](/docs/foundry/data-connection/architecture/#foundry-worker-with-agent-proxy-policy), the agent still initiates an outbound WebSocket to Foundry, and all traffic to your source systems still originates from the agent inside your network — no new inbound paths into your network, same model as agent worker. What moves is *where capabilities execute*, not *how Foundry reaches your systems*.

### What happens to my existing agent worker sources?

Existing agent worker sources will continue to work. Agent worker is legacy, fully supported. When you are ready, migrate using the [guided wizard](/docs/foundry/data-connection/migrate-to-foundry-worker/#migration-steps). The migration is reversible for 30 days.

### What about agent proxy?

**Agent proxy is not the same as agent worker.** Agent proxy is a networking mode for Foundry worker, not a worker type. If "agent" appears in a discussion about a new source, agent proxy is almost always what is meant. See [architecture](/docs/foundry/data-connection/architecture/) for the architecture diagrams.

## Switch source from agent worker to Foundry worker

Existing agent-based sources should be migrated to a Foundry worker whenever possible. To migrate an existing agent worker source to a Foundry worker, see [Migrate to Foundry worker](/docs/foundry/data-connection/migrate-to-foundry-worker/).
