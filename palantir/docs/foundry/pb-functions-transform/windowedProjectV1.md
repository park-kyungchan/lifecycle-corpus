---
title: "Documentation | Pipeline Builder Transforms > Project over window"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/windowedProjectV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Project over window

> Supported in: Batch, Faster, Streaming

Performs the specified aggregations on the data within the window. Emits one row each time a new row is received.

**Transform categories**: Aggregate

## Declared arguments

* **Dataset:** Dataset to perform aggregations on.<br>*Table*
* **Expressions:** List of expressions to evaluate over the window.<br>*List\<Expression\<AnyType>>*
* **Window:** Window to group data by.<br>*Window*
