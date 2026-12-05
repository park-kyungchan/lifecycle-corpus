---
title: "Documentation | Understand and manage datasets > Understand out-of-date datasets"
source_url: "https://www.palantir.com/docs/foundry/data-lineage/stale-datasets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Understand out-of-date datasets

There are a few reasons why your dataset may not be up to date. Common scenarios to explore are:

* Is my dataset build failing?
* Is there an upstream dataset that has not built and is not up to date?
* Have we received up-to-date data from the source?

You can easily answer these questions by using Data Lineage.

* First, verify the status of each of the resources in your pipeline by opening up the dataset of interest in Data Lineage and right-clicking on the node. <br><br>
  ![Expand selected node](/docs/resources/foundry/data-lineage/expand-node-data-lineage.png) <br><br>
* Then, select **Expand node**. You can see all of the ancestor nodes for that dataset by clicking the double left arrow above **Expand parents**. <br><br>
  ![Expand parents after expanding node](/docs/resources/foundry/data-lineage/parent-node.png) <br><br>
* Next, select the **Build status** option in the **Node color options** dropdown in the top right of Data Lineage to see the build status of every resource in your pipeline. This view of your pipeline will make it much easier to diagnose stale datasets.

![Choose build status node color](/docs/resources/foundry/data-lineage/node-color-build-status.png)
