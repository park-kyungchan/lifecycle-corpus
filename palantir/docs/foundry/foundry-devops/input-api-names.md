---
title: "Documentation | Products > Input API names"
source_url: "https://www.palantir.com/docs/foundry/foundry-devops/input-api-names/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Input API names

Input API names identify your product's inputs in the public Marketplace APIs. Callers use these stable names to discover inputs, supply values for installations and upgrades, and inspect an installation's current inputs. For more information, see the [Marketplace installations API reference](/docs/foundry/api/v3/marketplace-v3-resources/marketplace-installations).

Each input's API name is separate from its display title and is preserved across product versions. If your product version has inputs, enable API name generation before publishing it for installation through the Foundry API.

## Enable API names

To generate names when [creating a product](/docs/foundry/foundry-devops/create-products/) or preparing a new version:

1. Open **Settings** in your product draft.
2. Find **Foundry API settings** and enable **Enable API names for inputs**.

DevOps automatically assigns names based on input titles. For example, an input titled `Source dataset` can receive the API name `sourceDataset`.

![The Foundry API settings show Enable API names for inputs enabled.](/docs/resources/foundry/foundry-devops/input-api-names-settings.png)

## Review and customize names

Select an input in the **Inputs** table to open its **Details** panel, then select its **API name** value to edit it. Choose descriptive names that callers can understand.

![The Details panel displays the currently assigned API name.](/docs/resources/foundry/foundry-devops/input-api-names-details.png)

When customizing names, follow these rules:

* Use between one and 100 characters.
* Start with a letter or underscore, followed by letters, digits, or underscores. Unicode identifiers are supported and must use NFKC normalization.
* Do not use reserved keywords: `y`, `n`, `yes`, `no`, `true`, `false`, `on`, `off`, or `null`, regardless of capitalization.
* Use distinct names for top-level inputs and for nested inputs that share a parent.

![Modifying an input API name provides immediate validation feedback.](/docs/resources/foundry/foundry-devops/input-api-names-validation.png)

The public APIs reference nested inputs using dot-separated names that include their parents. For example, the `customerId` column under `sourceDataset` is referenced as `sourceDataset.customerId`. Set the column's own API name to `customerId`; the API adds the parent name.

To edit several names together, select multiple inputs and choose **Set {N} API names**, where `{N}` is the number of selected inputs. Review your changes and select **Save**.

![The bulk action toolbar shows Set 3 API names for three selected inputs.](/docs/resources/foundry/foundry-devops/input-api-names-bulk-setting.png)

## Ontology API names

Input API names identify inputs within your product. Ontology resource API names used by [input presets](/docs/foundry/foundry-devops/input-presets/#cross-environment-compatibility) identify resources supplied for those inputs.

## API name stability

New product versions retain previously published input API names so callers can continue using their existing input maps.

:::callout{theme="warning"}
Changing published input API names or disabling **Enable API names for inputs** can break existing workflows. Disabling generation clears all assigned names for the draft version.
:::

If you make either change, the publish dialog requires you to acknowledge the potential impact before proceeding. To avoid breaking callers, restore the previous names or re-enable generation before publishing.

![The publish dialog warns that changing published input API names may break consumers.](/docs/resources/foundry/foundry-devops/input-api-names-publish-warning.png)
