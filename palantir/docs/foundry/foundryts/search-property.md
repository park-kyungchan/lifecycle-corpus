---
title: "Documentation | API Reference > search.Property"
source_url: "https://www.palantir.com/docs/foundry/foundryts/search-property/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# foundryts.search.Property

## *class* foundryts.search.Property(name, property\_type, field, should\_normalize=False, force\_analyze=False)

A FoundryTS wrapper for an Ontology object property.

This class is used internally for evaluating [`Search`](/docs/foundry/foundryts/search-search/) queries. As a result of
[`ontology()`](/docs/foundry/foundryts/search-ontology/#foundryts.search.ontology), instances of [`Property`](#foundryts.search.Property) will be evaluated for [`Search`](/docs/foundry/foundryts/search-search/) expressions.

* **Parameters:**
  * **name** ([*str*](https://docs.python.org/3/library/stdtypes.html#str)) – Name of the Ontology object property.
  * **property\_type** ([*type*](https://docs.python.org/3/library/functions.html#type)) – The type of values in the property as a Python time. Review corresponding supported types in the
    [↗ Platform documentation](/docs/foundry/object-link-types/properties-overview/#supported-property-types).
  * **should\_normalize** ([*bool*](https://docs.python.org/3/library/functions.html#bool) *,* *optional*) – Whether to normalize the name of the Ontology property. (default is False).
  * **force\_analyze** ([*bool*](https://docs.python.org/3/library/functions.html#bool) *,* *optional*) – (DEPRECATED) Whether to reference raw properties. (default is False).
