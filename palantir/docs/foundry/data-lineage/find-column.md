---
title: "Documentation | Understand and manage datasets > Find datasets with a given column"
source_url: "https://www.palantir.com/docs/foundry/data-lineage/find-column/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Find datasets with a given column

You can easily search for specific dataset columns within your Data Lineage graph:

* First, ensure you added all datasets of interest in your pipeline to your lineage graph.

* Next, select all datasets of interest by using **Drag select mode** in the Tools toggle in the upper left hand corner of the app. You can also hold down `Ctrl / Command` to select multiple nodes at once, or use `Ctrl / Command + A` to select all nodes. <br><br>
  ![Select datasets with Select mode](/docs/resources/foundry/data-lineage/select-mode.png) <br><br>

* Then, select **View histogram of selection properties** from the Data Lineage sidebar. <br><br>
  ![View histogram of selection properties](/docs/resources/foundry/data-lineage/view-histogram.png) <br><br>

* Under the **Frequent Columns** section, you can see the most frequent columns by name in your selection.

* Click one of the columns to highlight the datasets in your selection that contain this column. <br><br>
  ![View frequent columns in histogram](/docs/resources/foundry/data-lineage/column-search-dataset.png) <br><br>
