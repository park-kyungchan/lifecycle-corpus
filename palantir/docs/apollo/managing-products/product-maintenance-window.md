---
title: "Documentation | Managing Products > Product maintenance windows"
source_url: "https://www.palantir.com/docs/apollo/managing-products/product-maintenance-window/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Product maintenance windows

Product maintenance windows (MW) are scheduled recurring time ranges during which Apollo can perform maintenance actions such as making changes to Entities tracking the Product or promoting the Product's Releases between Release Channels.

Apollo will calculate a [resolved maintenance window](/docs/apollo/core/plans-and-constraints/#how-apollo-calculates-an-entitys-resolved-maintenance-window) for each Entity in an Environment based on the Entity's declared maintenance window and the Product's maintenance window.

## Defining Product maintenance windows

Navigate to the Product's **Upgrades** tab in the Product **Settings** page.
Use the **Product maintenance windows** section to define the date and time windows when it is acceptable to perform actions on an Entities tracking such as Product upgrades and configuration changes. Automated release promotion for Releases of the Product will only happen during the maintenance window. Manual promotion is unaffected by this [configuration](/docs/apollo/core/release-channels/#release-channel-promotion).

![Edit Product settings](/docs/resources/apollo/managing-products/edit-product-settings.png)
