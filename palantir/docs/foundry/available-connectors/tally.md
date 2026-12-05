---
title: "Documentation | Available connectors > Tally"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/tally/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Tally

<!-- BEGIN GENERATED:intro -->

The Tally connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Tally.

To create a new Tally source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Tally-specific configuration and networking. For the complete property reference, see the [official Tally driver documentation ↗](https://cdn.cdata.com/help/HTK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The Tally connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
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
| [`URL` ↗](https://cdn.cdata.com/help/HTK/jdbc/RSBTally_p_URL.htm) | Mandatory | The URL of the Tally instance. Default value is http://{hostname or server ip}:9000. | `https://{serverAddress}:9000` |
| [`Company` ↗](https://cdn.cdata.com/help/HTK/jdbc/RSBTally_p_Company.htm) | Recommended | The Name of the Company in Tally. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always. URL connection property, i.e., `URL=http://192.168.1.100:9000` |

<!-- END GENERATED:networking -->
