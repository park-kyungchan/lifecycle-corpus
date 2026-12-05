---
title: "Documentation | Pipeline Builder Transforms > New operator chain"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/newOperatorChainV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# New operator chain

> Supported in: Streaming

Advanced flink feature, starts new operator chain here.

**Transform categories**: Other

## Declared arguments

* **Dataset:** Dataset to create new operator chain after.<br>*Table*
* *optional* **Slot sharing group:** Optional slot sharing group. Advanced flink concept to control which slot / task manager this operator chain is scheduled on.<br>*Literal\<String>*
