---
title: "Documentation | Pipeline Builder Expressions > Current timestamp"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/currentTimestampV2/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Current timestamp

> Supported in: Batch, Faster, Streaming

Returns the current timestamp. In batch and faster pipelines, this is the time the computation started, so every row has the same value. In streaming pipelines, this is the time each row is processed.

**Expression categories:** Datetime

## Declared arguments

This function does not take any arguments.

**Output type:** *Timestamp*
