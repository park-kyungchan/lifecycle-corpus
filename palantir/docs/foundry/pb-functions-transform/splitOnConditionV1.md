---
title: "Documentation | Pipeline Builder Transforms > Split on condition"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/splitOnConditionV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Split on condition

> Supported in: Batch, Faster

Split an input into two outputs based on chosen condition.

**Transform categories**: Other

## Declared arguments

* **Condition:** Rows where this condition is true will be split into the true output, and rows where this condition is false will be split into the false output.<br>*Expression\<Boolean>*
* **Input:** The input to split.<br>*Table*
