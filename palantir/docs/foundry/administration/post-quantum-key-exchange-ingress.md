---
title: "Documentation | Enrollment settings > Post-quantum key exchange for ingress"
source_url: "https://www.palantir.com/docs/foundry/administration/post-quantum-key-exchange-ingress/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Post-quantum key exchange for network ingress

Post-quantum cryptography (PQC) key exchange protects traffic to your Foundry domains from adversaries who record it now and decrypt it later. This page describes how to determine which clients negotiate post-quantum key exchange, and how to require it for a domain without disrupting the clients that depend on that domain. For background and the egress equivalent, review [Post-quantum cryptography transition](/docs/foundry/administration/post-quantum-cryptography-transition/). For general ingress setup, review [Configure network ingress](/docs/foundry/administration/configure-ingress/).

:::callout{theme="neutral"}
The ability to require post-quantum key exchange for a domain may not yet be available for your enrollment. Contact Palantir Support to request access.
:::

## Assess readiness with observability

The **Post-quantum observability** tab reports which traffic to your domains negotiated post-quantum key exchange and identifies the clients that did not. To open it, select **Network ingress** in Control Panel and open the tab. To view a single domain, select the domain's actions menu, then select **View observability**. Alternatively, navigate to the tab and filter for a domain and/or a subdomain.

![The Post-quantum observability tab shows the share of requests that negotiated post-quantum key exchange.](/docs/resources/foundry/administration/network-ingress-pqc-observability.png)

### What the views show

The tab contains three views, which answer the following questions:

* What portion of requests negotiated post-quantum key exchange?
* Which domains receive post-quantum traffic, and which do not?
* Which clients, identified by user agent, negotiate post-quantum key exchange, and which do not?

Use the selectors at the top of the tab to set a time range and to narrow the results to an exact domain or to a domain and its subdomains.

The views report the method that each connection negotiated, not the methods that the client offered. A low share does not necessarily mean that a client lacks support. A proxy between the client and Foundry, such as a security appliance that inspects Transport Layer Security (TLS) traffic, terminates the client's connection and opens its own to Foundry. The share then reflects the proxy's support rather than the client's. Treat a low share as an indicator that warrants investigation.

### Identify clients that are not negotiating post-quantum key exchange

To find the clients that need attention, work through the following steps:

1. Select a time range long enough to include infrequent callers. A client that connects weekly does not appear in a one-day view. You can select a range of up to 30 days.
2. Use the per-domain view to identify the domains with the lowest share, starting with those that serve users or systems that cannot be updated easily. The per-domain view does not appear when you filter to a single exact domain, so select **All domains** in the domain selector.
3. Open the user agent view for each of those domains. Older browser versions and non-browser clients, such as scripts, command-line tools, integrations, and webhook senders, are the likely candidates, because their TLS libraries may not support TLS 1.3 with a hybrid key exchange. Scheduled jobs and webhooks warrant particular attention, since failures there often go unnoticed.
4. Check whether the client network sits behind a TLS-inspecting proxy or security appliance, which obscures what the end clients support.
5. Update or reconfigure the clients that you identify, then review the views again as new traffic arrives.

## Before you require post-quantum key exchange

Complete these checks before you turn on the requirement for a domain:

* Confirm that every client connecting to the domain supports TLS 1.3 and a hybrid post-quantum key exchange.
* Identify each domain and subdomain to protect, and configure each one separately. The requirement applies only to the exact domain: requiring it for `example.com` does not cover `app.example.com`. It covers every connection to a domain, including connections through **Palantir access**, described under [Advanced settings](/docs/foundry/administration/configure-ingress/#advanced-settings).
* If you use Code Workspaces, custom widgets, or the Docker registry, ensure you have provisioned subdomains for them, as described in [Request a subdomain](/docs/foundry/administration/configure-domains-and-certificates/#request-a-subdomain). To require post-quantum key exchange for their traffic, configure each subdomain separately.
* Confirm that you have the Enrollment Administrator or Information Security Officer role. By default, these roles can edit ingress configuration for the enrollment, as described in [Configure network ingress](/docs/foundry/administration/configure-ingress/#configure-network-ingress-in-control-panel). The change goes through the process in [Make a change request](/docs/foundry/administration/configure-ingress/#make-a-change-request).
* Because enabling the requirement may interrupt existing connections, schedule the change for a period in which an interruption is acceptable and designate who will disable it if a critical client is blocked.

:::callout{theme="danger"}
Requiring post-quantum key exchange for the domain that you use to reach Control Panel can lock you out of the setting that disables it. Before you enable the requirement for that domain, verify that your own browser and network negotiate post-quantum key exchange. If you are locked out, review the recovery options in [Troubleshoot rejected connections](#troubleshoot-rejected-connections).
:::

## Require post-quantum key exchange for a domain

When you require post-quantum key exchange for a domain, connections to it must use TLS 1.3 with a hybrid post-quantum key exchange group such as `X25519MLKEM768`. The requirement is off by default. Without it, a domain also accepts connections that do not use post-quantum key exchange, unless Palantir requires post-quantum key exchange for your entire environment.

:::callout{theme="warning"}
Requiring post-quantum key exchange blocks every client that cannot negotiate it, including all TLS 1.2 clients. Verify client support with the observability views before you enable it.
:::

If a change request is already pending for a domain, you cannot edit its setting until you update or resolve that request.

To require post-quantum key exchange for a domain:

1. In Control Panel, select **Network ingress** and open the **Domains** tab.
2. Find the card for the domain or subdomain. A **PQC not required** tag on the card shows that the requirement is off.
3. On the card, turn on **Require post-quantum key exchange** in the **Internet traffic** area. <br><br>
   ![A domain card shows the PQC not required tag and the post-quantum key exchange switch.](/docs/resources/foundry/administration/network-ingress-pqc-domains.png) <br><br>
4. Select **Request changes**, provide a justification, and submit the change request.
5. After the change is approved, confirm that the domain shows a **PQC required** tag.

## Troubleshoot rejected connections

A client that cannot negotiate TLS 1.3 with a post-quantum key exchange fails to connect, and the resulting error depends on the client. The observability views count requests, and a connection that fails during the TLS handshake never sends a request, so rejected clients do not appear in the views. Identify rejected clients through client logs and reports from users.

After you enable the requirement, a rising post-quantum share can indicate either that clients were updated or that blocked clients stopped appearing. Compare total request volume before and after the change to distinguish the two. To resolve a rejection, update the client to support TLS 1.3 with a hybrid post-quantum key exchange. Alternatively, disable the requirement for the domain until the client is ready.

If the requirement locks you out of Control Panel, your options depend on what cannot negotiate post-quantum key exchange:

* If your browser or other client does not support it, you might regain access by switching to one that supports TLS 1.3 with a hybrid post-quantum key exchange.
* If a web application firewall, TLS-inspecting proxy, or other security appliance between you and Foundry does not support it, bypass or upgrade the appliance.

You can also contact Palantir Support to disable the requirement for the domain.

## Disable the requirement

To disable the requirement:

1. In Control Panel, select **Network ingress** and open the **Domains** tab.
2. On the domain's card, turn off **Require post-quantum key exchange** in the **Internet traffic** area.
3. Select **Request changes**, provide a justification, and submit the change request.
4. After the change is approved, confirm that the domain shows a **PQC not required** tag.
