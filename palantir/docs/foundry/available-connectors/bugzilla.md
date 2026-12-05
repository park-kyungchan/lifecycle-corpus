---
title: "Documentation | Available connectors > Bugzilla"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/bugzilla/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bugzilla

<!-- BEGIN GENERATED:intro -->

The Bugzilla connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Bugzilla.

To create a new Bugzilla source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Bugzilla-specific configuration and networking. For the complete property reference, see the [official Bugzilla driver documentation ↗](https://cdn.cdata.com/help/SBK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Bugzilla connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`APIKey` ↗](https://cdn.cdata.com/help/SBK/jdbc/RSBBugzilla_p_APIKey.htm) | Mandatory | An ApiKey to authenticate to your account. API keys can be created in the Preferences > API Keys section. | — |
| [`URL` ↗](https://cdn.cdata.com/help/SBK/jdbc/RSBBugzilla_p_URL.htm) | Mandatory | The URL to the Bugzilla server used for logging in. | `https://<BugzillaURL>` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always |

<!-- END GENERATED:networking -->
