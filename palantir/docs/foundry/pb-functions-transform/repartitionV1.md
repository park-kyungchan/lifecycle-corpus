---
title: "Documentation | Pipeline Builder Transforms > Repartition data"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/repartitionV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Repartition data

> Supported in: Batch, Faster

Forces a shuffle of the data based on optionally provided partitioning columns and a resulting number of partitions. If these are not provided, the partitioning will be determined automatically.

**Transform categories**: Other

## Declared arguments

* **Dataset:** Dataset to perform aggregate on.<br>*Table*
* *optional* **Incremental partition count:** Number of partitions to reshuffle to if the build is incrementally updated.<br>*Literal\<Integer>*
* *optional* **Number of partitions:** Number of partitions to reshuffle to.<br>*Literal\<Integer>*
* *optional* **Partitioning columns:** Specifies the list of columns to be used for repartitioning.<br>*List\<Column\<AnyType>>*
