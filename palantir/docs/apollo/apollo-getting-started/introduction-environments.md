---
title: "Documentation | Getting started > Connect an Environment"
source_url: "https://www.palantir.com/docs/apollo/apollo-getting-started/introduction-environments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Connect a Spoke Environment

The Apollo Hub is capable of managing many different types of Environments. The first step in using Apollo is to install Apollo’s [Spoke Control Plane](/docs/apollo/core/spoke-control-plane/) in your Kubernetes clusters so that they can be managed by your Apollo Hub. Your Hub is already running services that store Environment-specific configuration like maintenance windows and the list of Product versions that should exist in the Environment. The Hub also manages how your Environments should receive Product upgrades.

Follow the steps outlined in [Connect New Environment](/docs/apollo/managing-environments/connect-new-environment/) to create a new Environment in Apollo and connect it to your Kubernetes cluster.

You can repeat this process to connect more Kubernetes clusters to Apollo.

**Next → [Create a new Product and Product Release](/docs/apollo/apollo-getting-started/introduction-products/)**
