---
title: "Documentation | Pipeline Builder Transforms > Coalesce data"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/coalesceV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Coalesce data

> Supported in: Batch, Faster

Operation to reduce the number of partitions. If you have 1000 partitions and you coalesce to 100 there will not be a shuffle, instead each of the 100 new partitions will claim 10 of the current partitions. If a larger number of partitions is requested, it will stay at the current number of partitions.

**Transform categories**: Other

## Declared arguments

* **Dataset:** Dataset to perform coalesce on.<br>*Table*
* **Number of partitions:** Number of partitions to coalesce to.<br>*Literal\<Integer>*
