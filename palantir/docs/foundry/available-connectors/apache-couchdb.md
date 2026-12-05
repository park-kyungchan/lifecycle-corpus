---
title: "Documentation | Available connectors > Apache CouchDB"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/apache-couchdb/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Apache CouchDB

<!-- BEGIN GENERATED:intro -->

The Apache CouchDB connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for Apache CouchDB.

To create a new Apache CouchDB source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for Apache CouchDB-specific configuration and networking. For the complete property reference, see the [official Apache CouchDB driver documentation ↗](https://cdn.cdata.com/help/JCK/jdbc/pg_connectionj.htm).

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
| [`AuthScheme` ↗](https://cdn.cdata.com/help/JCK/jdbc/RSBApacheCouchDB_p_AuthScheme.htm) | Mandatory | The type of authentication to use when connecting to Apache CouchDB. | `Basic` |
| [`URL` ↗](https://cdn.cdata.com/help/JCK/jdbc/RSBApacheCouchDB_p_URL.htm) | Mandatory | The URL used to connect to the Apache CouchDB. | `https://{serverAddress}:{port}` |
| [`Password` ↗](https://cdn.cdata.com/help/JCK/jdbc/RSBApacheCouchDB_p_Password.htm) | Recommended | Specifies the password of the authenticating user account. | — |
| [`User` ↗](https://cdn.cdata.com/help/JCK/jdbc/RSBApacheCouchDB_p_User.htm) | Recommended | Specifies the user ID of the authenticating Apache CouchDB user account. | — |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:networking -->

## Networking

The table below lists the domains that the source must be able to access to run.

For each domain, add a corresponding [egress policy](/docs/foundry/administration/configure-egress/). If the source is hosted on-premises and not directly reachable from Foundry, use an [agent proxy egress policy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) instead. The agent host itself must also be able to reach the listed domains. See [using an agent as a proxy](/docs/foundry/data-connection/agent-proxy/) for details.

| Domain  | Required |
|--- |--- |
| \<URL> | Always |

<!-- END GENERATED:networking -->
