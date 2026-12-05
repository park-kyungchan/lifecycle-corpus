---
title: "Documentation | Stores > Manage store tags"
source_url: "https://www.palantir.com/docs/foundry/foundry-devops/manage-store-tags/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Manage store tags

Marketplace products can now be tagged to allow a smooth store-browsing experience and improve product discovery for installers. **Tags** are labels that can be applied to products and a **Category** is a collection of tags. These can be used to filter products in the [Marketplace store](/docs/foundry/marketplace/browse-products/#store). For required permissions, refer to [edit store tags permissions](/docs/foundry/foundry-devops/manage-store-permissions/#edit-store-tags-permissions).

![A view of a store page with filters available.](/docs/resources/foundry/foundry-devops/store-page-with-filters.png)

## Configuring categories and tags on the store

Tags are defined on the store level and only exist within the given store. Tags are organized into categories. These can be configured via the **Settings** option located on the DevOps homepage.

![Configure categories and tags on store via the Settings option.](/docs/resources/foundry/foundry-devops/configure-categories-and-tags-on-store.png)

The names of categories and tags can be edited after being created, but there cannot be duplicate category names within a store, or duplicate tag names within a category. Categories and tags can only be permanently deleted, which also deletes any relevant tags from products they have been applied to. Once deleted, categories and tags cannot be restored, and tags will need to be re-created and re-added to products. Categories can be re-ordered here to control the ordering of the category filters in the Marketplace Store.

## Applying tags on products

Once tags have been defined on the store, they can then be applied to the relevant products. To apply tags, you have to create and publish a new version of the product.

![Apply tags to products under the Categories and tags section on the general information stage.](/docs/resources/foundry/foundry-devops/apply-tags-to-products.png)
