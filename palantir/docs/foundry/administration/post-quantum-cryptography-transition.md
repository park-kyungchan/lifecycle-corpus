---
title: "Documentation | Enrollment settings > Post-quantum cryptography transition"
source_url: "https://www.palantir.com/docs/foundry/administration/post-quantum-cryptography-transition/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Post-quantum cryptography transition

A sufficiently powerful quantum computer could break the public-key algorithms that protect much of today's network traffic. Adversaries can record encrypted traffic now and decrypt it once such an attack becomes practical, an approach known as "harvest now, decrypt later." Data that will still be sensitive at that point is therefore exposed today.

Post-quantum cryptography (PQC) replaces these algorithms with ones designed to withstand such attacks. This page supports administrators and security teams who are moving Foundry network traffic from classical cryptography to PQC to protect data in transit. It describes the capabilities that Control Panel provides, the order in which to use them, and their limits. You can observe how much traffic already uses post-quantum key exchange and require it where you are ready. You can do both for connections that leave Foundry (network egress) and for connections that reach your domains (network ingress).

## Scope and technical details

These capabilities apply to key exchange, the handshake that establishes the secret protecting each encrypted connection. The public-key algorithms that this handshake relies on today, such as RSA and elliptic-curve cryptography, are the ones at risk. In Transport Layer Security (TLS) 1.3, the current version of the protocol behind HTTPS, post-quantum key exchange uses groups such as `X25519MLKEM768`. That group is a hybrid that pairs a classical algorithm with a post-quantum algorithm. Clients limited to TLS 1.2 cannot negotiate these groups.

## Compare egress and ingress

Egress and ingress support the same two actions, observing and enforcing, but they differ in what they can show and where enforcement applies. Offered and negotiated results can differ: a client "offers" key exchange methods in its opening message, and the connection "negotiates" the method that the server selects from them. The following table compares the two directions:

| Aspect | Network egress | Network ingress |
|--------|----------------|-----------------|
| Traffic covered | Connections that start inside Foundry and reach external systems | Connections that start outside Foundry and reach your domains |
| What you can observe | Whether the workload that opened the connection offered post-quantum key exchange and whether the connection negotiated it. The workload can be a Foundry component or code that you write and run in Foundry. | The share of requests that negotiated post-quantum key exchange, by domain and by user agent. What clients offered is not reported. |
| Where enforcement applies | Eligible egress policies, which are currently direct connections that use TLS on port `443`. | One domain at a time. Subdomains do not inherit the setting. |
| Detailed steps | [Configure network egress](/docs/foundry/administration/configure-egress/) and [Network egress observability](/docs/foundry/administration/network-egress-observability/#assess-post-quantum-cryptography-readiness) | [Post-quantum key exchange for network ingress](/docs/foundry/administration/post-quantum-key-exchange-ingress/) |

## Plan your transition

Support for post-quantum key exchange depends on the runtimes and libraries at both ends of a connection, and it is still arriving across the industry. Some Foundry components run on runtime versions that do not yet offer it by default, and Palantir is updating these components. Before you enforce post-quantum key exchange on an egress policy, confirm with the observability views that its workloads offer it.

:::callout{theme="warning"}
Enforcement rejects every connection in the enforced scope that does not negotiate TLS 1.3 with a supported post-quantum key exchange group. Changing the setting may interrupt existing connections. For egress, both the workload and the destination must support one of the groups listed in [Configure network egress](/docs/foundry/administration/configure-egress/#require-post-quantum-key-exchange). For ingress, every client that connects to the domain must support post-quantum key exchange.
:::

The recommended sequence uses observability to determine when each scope is ready for enforcement:

1. Use the observability views to measure how much of your traffic already negotiates post-quantum key exchange.
2. Identify the destinations and clients that cannot yet support post-quantum key exchange, then ask their owners to upgrade them or exclude them from the enforcement scope:
   * For egress, compare what the workload offered with what each connection negotiated. If the workload offered post-quantum key exchange but the connection did not negotiate it, the destination probably does not support it or did not select it.
   * For ingress, because offers are not reported, a low share does not identify the cause. Follow the steps in [Identify clients that are not negotiating post-quantum key exchange](/docs/foundry/administration/post-quantum-key-exchange-ingress/#identify-clients-that-are-not-negotiating-post-quantum-key-exchange).
3. Begin enforcement with a single egress policy or ingress domain whose connections already negotiate post-quantum key exchange.
4. Confirm that expected traffic still succeeds before extending enforcement to further scopes. Egress logs record denied connections as `Egress denied by PQC policy`. Ingress observability does not show connections rejected during the TLS handshake. To find them, follow [Troubleshoot rejected connections](/docs/foundry/administration/post-quantum-key-exchange-ingress/#troubleshoot-rejected-connections).
