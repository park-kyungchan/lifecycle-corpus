---
title: "Documentation | Pipeline Builder Transforms > Window"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/windowV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Window

> Supported in: Batch, Faster

Performs the specified aggregations on the input dataset grouped by a set of columns.

**Transform categories**: Aggregate, Popular

## Declared arguments

* **Dataset:** Dataset to perform aggregate on.<br>*Table*
* **Expressions:** List of expressions to evaluate over window.<br>*List\<Expression\<AnyType>>*
* **Window:** Window to operate over.<br>*Window*
