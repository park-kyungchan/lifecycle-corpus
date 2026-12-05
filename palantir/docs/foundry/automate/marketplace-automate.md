---
title: "Documentation | Automate > Add an automation to a Marketplace product"
source_url: "https://www.palantir.com/docs/foundry/automate/marketplace-automate/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Add automations to a Marketplace product

Use [Foundry DevOps](/docs/foundry/devops/overview/) to include your automations in [Marketplace products](/docs/foundry/devops/core-concepts/#product) for other users to install and reuse. [Learn how to create your first product.](/docs/foundry/foundry-devops/create-products/)

:::callout{theme="warning"}
Marketplace products do not support the following automation features:

* Automations using [saved object sets](/docs/foundry/object-explorer/save-explorations/)
* Automations with recipients that are not groups

Separately, automations that use an [action](/docs/foundry/automate/effect-actions/) or [AIP Logic](/docs/foundry/automate/effect-logic/) effect cannot be installed in **[Production mode](/docs/foundry/foundry-devops/create-products/#installation-mode)** because automations with these effects do not automatically upgrade.
:::

## Add automations to products

To add an automation to a product, first [create a product](/docs/foundry/foundry-devops/create-products/), then [add outputs](/docs/foundry/foundry-devops/create-products/#add-outputs). Choose the **Add files** option to navigate to the automation from within the [Compass](/docs/foundry/compass/overview/) filesystem and add it to your product.

## Upgrade automations

Follow the [Marketplace upgrade workflow](/docs/foundry/marketplace/upgrades/#manual-upgrades) to upgrade products containing automations.

For automations with [third-party application ownership](/docs/foundry/automate/third-party-app-ownership/), Marketplace automatically reuses the existing valid credentials when both of the following conditions are met:

* The automation keeps the same application owner.
* You have permission to [rotate that application's client secret](/docs/foundry/platform-security-third-party/danger-zone-actions/#rotate-a-client-secret).

Reusing credentials does not rotate the secret.

If either condition is not met, Marketplace prompts you to enter a valid client ID and client secret for the application before you can continue the upgrade.
