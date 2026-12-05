---
title: "Documentation | API Reference > FoundryTS"
source_url: "https://www.palantir.com/docs/foundry/foundryts/foundryts/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# foundryts.FoundryTS

## *class* foundryts.FoundryTS(\*args, \*\*kwargs)

The singleton that sends queries to the FoundryTS backend under the hood.

This singleton is automatically initialized using environment variables and the user is not required to initialize
an instance for calling FoundryTS supported functions.

## Examples

```pycon
>>> fts = FoundryTS()
```

#### *property* search

Property for searching the Ontology with [`foundryts.search.Search`](/docs/foundry/foundryts/search-search/).

We recommend using this property to perform search as it enforces safeguards for the searching in
the Foundry ecosystem.

## Examples

```pycon
>>> fts = FoundryTS()
>>> objects = fts.search.series(metadata.property == 'value')
NodeCollection(...)
```
