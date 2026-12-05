---
title: "Documentation | Notepad > Add documents and templates to a Marketplace product"
source_url: "https://www.palantir.com/docs/foundry/notepad/marketplace-notepad/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Add documents and templates to a Marketplace product

Use [Foundry DevOps](/docs/foundry/devops/overview/) to include your Notepad documents and [Notepad templates](/docs/foundry/notepad/templates-overview/) in [Marketplace products](/docs/foundry/devops/core-concepts/#product) for other users to install and reuse. [Learn how to create your first product.](/docs/foundry/foundry-devops/create-products/)

## Supported features

Marketplace products currently support Notepad documents and templates with the following widget types:

* List
* Hyperlink
* Anchor link
* Resource link
* Table
* Image
* LaTeX
* User mention
* Current date
* Page break
* Quiver dashboard
* Value embed
* Conditional section
* Functions on objects
* Object card
* Object media preview
* Object property
* Row generator table
* Section generator

Support for additional Palantir-created default Notepad widgets is coming soon.

## Add Notepad documents and templates to products

To add a Notepad resource to a product, first [create a product](/docs/foundry/foundry-devops/create-products/), then [add outputs](/docs/foundry/foundry-devops/create-products/#add-outputs). Choose the **Add files** option to navigate to the Notepad document or template from within the [Compass](/docs/foundry/compass/overview/) filesystem and add it to your product.

When adding a Notepad template, you will be prompted to select a template version.

![select version](/docs/resources/foundry/notepad/marketplace-select-template-version.png)

## Add embedded resources to products

Your document or template must be packaged alongside any referenced Foundry resources, such as Quiver dashboards and functions. Widgets referencing the same resource must refer to the same version.
