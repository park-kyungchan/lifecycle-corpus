---
title: "Documentation | Peer Manager > Core concepts"
source_url: "https://www.palantir.com/docs/foundry/peer-manager/core-concepts/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Core concepts

This page provides an introduction to the core concepts for peering that are relevant to Peer Manager.

## Peer connections

Once established, you can use peer connections to share data between distinct [spaces](/docs/foundry/security/orgs-and-spaces/#spaces) across two Foundry [enrollments](/docs/foundry/administration/enrollments-and-organizations/). A peer connection's configuration controls the types of data that may peer, the direction the data will peer, and the set of [classification](/docs/foundry/security/classification-based-access-controls/) and other [markings](/docs/foundry/security/markings/) that can peer over the connection.

### Data types

Through a peer connection, you can peer [Foundry objects](/docs/foundry/object-link-types/object-types-overview/), [object sets configured in Object Explorer](/docs/foundry/ontology/core-concepts/#object-type), and [Gotham files](/docs/foundry/peer-manager/configure-file-peering/).

:::callout{theme="neutral"}
It is not yet possible to peer other Foundry resources over an established peer connection, such as [Workshop](/docs/foundry/workshop/overview/) applications. However, you can use [Marketplace](/docs/foundry/marketplace/overview/) to distribute Workshop applications as well as other Foundry data products. When used together, Marketplace and peering enable you to create real-time collaborative workflows across enrollments.
:::

### Connection security

A peer connection's security defines the set of security markings that are allowed to peer over the connection.

The *classification* marking on the peer connection defines the highest classification that is allowed to peer. Resources with [Classification-based Access Control (CBAC)](/docs/foundry/security/classification-based-access-controls/) markings up to and including the peer connection's CBAC will be allowed to peer.

The [*markings*](/docs/foundry/security/markings/) on a peer connection provide an additional level of access control, as any markings on the resource to peer *must* be included in the peer connection's security.

Only data which satisfies the peer connection's security requirements may peer using that connection. Review the table below to help you determine how peering security functions in practice.

| Peer connection security | Resource to peer's classification | Resource to peer's additional markings | Will resource peer? |
| --- | --- | --- | --- |
| MOCK SECRET with no additional markings | MOCK UNCLASSIFIED | `Operational` | ❌ No. The  `Operational` marking on the resource to peer is not included on the peer connection. |
| MOCK SECRET with no additional markings | MOCK SECRET | None | ✅  Yes |
| MOCK SECRET with additional markings \[`Operational`, `Exercise`] | MOCK UNCLASSIFIED | `Operational` | ✅  Yes |
| MOCK SECRET with additional markings \[`Operational`, `Exercise`] | MOCK SECRET | None | ✅  Yes |

### Peer connection management permissions

Users can only manage a peer connection if they can manage the associated local space.

## How your enrollment appears to remote peers

When you peer with another enrollment, users on the remote peer enrollment can identify your enrollment by its [platform title configured by an **Enrollment administrator** in Control Panel](/docs/foundry/administration/configure-platform-experience/#configure-the-platform-title). Peer Manager displays the platform title under **Remote enrollment** in the **Peer connections** tab alongside the configured peer connections.

Any enrollment that participates in a peer connection should configure a platform title, ensuring remote peers can clearly identify the enrollment. If you do not set a platform title, then Peer Manager falls back to a potentially less descriptive identifier, such as the space name.

In addition to the platform title, Peer Manager also shares your enrollment's medium-sized [platform logo](/docs/foundry/administration/configure-platform-experience/#configure-the-platform-logo) with the remote peers after its configuration.

## Peering jobs

Peer Manager sends data between spaces via peering jobs. Each job corresponds to a specific data type sent in a particular direction. Peer Manager enumerates all jobs for a given connection in the connection's **Overview** page.

Export jobs run as either *concurrent* jobs, which peer data in real time as it changes, or *sequential* jobs, which run one at a time to backfill any data the real-time path missed. For a full explanation of job types, statuses, and how to filter the jobs table, see [Peering jobs](/docs/foundry/peer-manager/peering-jobs/).
