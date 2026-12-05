---
title: "Documentation | Sheets > Create and use table regions"
source_url: "https://www.palantir.com/docs/foundry/fusion/create-use-table-regions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create and use table regions

You can create a table out of any region in the spreadsheet – table regions enforce a strictly tabular format to a region and allow you to assign column headers, refer to columns by column names (vs cell references), sort the rows by any column, etc.

![table](/docs/resources/foundry/fusion/table.png)

Appending a new row to a table region grows the region, pushing down any values underneath as necessary.

:::callout{theme="warning" title="Sorting rearranges rows and cannot be turned off"}
Sorting in Fusion works differently from other spreadsheet tools that you may have used. Rather than simply presenting a sorted view of the data, performing a sort in Fusion actually rearranges the rows in a sheet so that the cells are in a sorted order. This means that a sort in Fusion cannot be "turned off" to return to the original ordering; instead, you will need to undo the sort in order to see the original ordering again.
:::
