---
title: "Documentation | Available connectors > RSS"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/rss/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# RSS

<!-- BEGIN GENERATED:intro -->

The RSS connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for RSS.

To create a new RSS source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for RSS-specific configuration and networking. For the complete property reference, see the [official RSS driver documentation ↗](https://cdn.cdata.com/help/RRK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟢 Generally available |
| Batch syncs | 🟢 Generally available |
| Incremental | 🟢 Generally available |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`URI` ↗](https://cdn.cdata.com/help/RRK/jdbc/RSBRSS_p_URI.htm) | Mandatory | The URI (Uniform Resource Identifier) of the feed. | `https://myservice/myfeed/` |
| [`AuthScheme` ↗](https://cdn.cdata.com/help/RRK/jdbc/RSBRSS_p_AuthScheme.htm) | Recommended | The scheme used for HTTP authentication. Accepted entries are NTLM, Basic, Digest, Negotiate and None. | `None` |
| [`AuthToken` ↗](https://cdn.cdata.com/help/RRK/jdbc/RSBRSS_p_AuthToken.htm) | Recommended | The token used for authentication. | — |

<!-- END GENERATED:configuration -->
