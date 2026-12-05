---
title: "Documentation | Pipeline Builder Expressions > Current date"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/currentDateV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Current date

> Supported in: Batch, Faster, Streaming

Returns the current date. In batch and faster pipelines, this is the date the computation started. In streaming pipelines, this is the date each row is processed.

**Expression categories:** Datetime

## Declared arguments

* *optional* **Time zone:** The time zone to use when computing the current date. Default is UTC.<br>*TimeZone*

**Output type:** *Date*
