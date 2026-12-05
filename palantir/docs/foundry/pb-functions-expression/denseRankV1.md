---
title: "Documentation | Pipeline Builder Expressions > Dense rank"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/denseRankV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Dense rank

> Supported in: Batch, Faster

Returns the rank of rows within a window partition, without any gaps. In case of ties the rows get same rank. The difference between rank and dense\_rank is that dense\_rank leaves no gaps in ranking sequence when there are ties.

**Expression categories:** Aggregate

## Declared arguments

This function does not take any arguments.

**Output type:** *Integer*
