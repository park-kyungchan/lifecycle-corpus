---
title: "Documentation | Pipeline Builder Transforms > Outer caching join"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-transform/frontendOuterCachingJoinV3/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Outer caching join

> Supported in: Streaming

Rows from the left & right inputs which meet all of the match conditions and are within the caching window, along with unmatched rows from both inputs.

**Transform categories**: Join

## Declared arguments

* **Default cache time unit:** Default unit for amount of time data will be cached for before eviction for both the lhs and rhs cache.<br>*Enum\<Days, Hours, Milliseconds, Minutes, Seconds, Weeks>*
* **Default cache time value:** Default value for the amount of time data will be cached for before eviction for both the lhs and rhs cache.<br>*Literal\<Long>*
* **Join key:** A list of columns from left and right input to join on.<br>*List\<Tuple\<Column\<AnyType>, Column\<AnyType>>>*
* **Left columns to keep:** Left columns to keep.<br>*List\<Column\<AnyType>>*
* **Left dataset:** Left dataset to use in join.<br>*Table*
* **Right columns to keep:** Right columns to keep.<br>*List\<Column\<AnyType>>*
* **Right dataset:** Right dataset to use in join.<br>*Table*
* *optional* **Prefix for columns from right:** Prefix for columns from right.<br>*Literal\<String>*
* *optional* **Rhs cache time override:** Value and unit of time that data from the rhs dataset will be cached for before eviction.<br>*Tuple\<Literal\<Long>, Enum\<Days, Hours, Milliseconds, Minutes, Seconds, Weeks>>*
