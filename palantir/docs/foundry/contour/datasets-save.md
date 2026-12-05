---
title: "Documentation | Datasets > Save as dataset"
source_url: "https://www.palantir.com/docs/foundry/contour/datasets-save/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Save as dataset

You can save the results of your analysis as a dataset in Foundry by clicking `Save as Dataset` at the bottom of your Contour path. You cannot save a path as a dataset if the path uses a [restricted view](/docs/foundry/security/restricted-views/) as an input.

If the path already has an associated dataset, the dataset will appear at the bottom of your Contour path. Click `Update` to update that dataset with new logic or data. If you change the logic in a Contour analysis, building a resulting dataset using Dataset Preview or the Data Lineage tool will not update the logic used to build the dataset. You must use the `Update` button to pick up logic changes. If you build through Dataset-app or Data Lineage, data updates will be picked up.

:::callout{theme="warning"}
All datasets built in Contour will always use the latest versions of the input datasets. This means that even if the analysis is using an older version of the data (for example, from using the Version Selector), the dataset built from the analysis will always use the latest versions.
:::

In a project scoped analysis, all inputs and outputs must be in scope to save the results of a path as a dataset. [Learn more about project references.](/docs/foundry/contour/project-references/)
