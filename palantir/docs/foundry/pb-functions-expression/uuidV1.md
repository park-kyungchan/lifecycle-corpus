---
title: "Documentation | Pipeline Builder Expressions > Universally unique identifier (uuid) (unstable)"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/uuidV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Universally unique identifier (uuid) (unstable)

> Supported in: Batch, Faster, Streaming

Returns a column of UUID. This is not deterministic and will not produce the same result on repeated builds. This is not the preferred way to build an id column and users should look into SHA-256 or others that are deterministic, for example UUID v5.

**Expression categories:** String

## Declared arguments

This function does not take any arguments.

**Output type:** *String*

## Examples

### Example 1: Base case

**Description:** Generate a column of UUID values (V4).

**Argument values:**

**Output:** 5c5622fe-e30e-4491-99b6-6213be506dec

***
