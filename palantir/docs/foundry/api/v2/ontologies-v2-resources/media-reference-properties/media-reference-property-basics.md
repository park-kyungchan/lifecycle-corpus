---
title: "Media Reference Property basics"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/media-reference-properties/media-reference-property-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
---
A MediaReference Property is a property that references a media item.

The Ontologies API currently returns only media references associated with a Media Set View.
Media references that identify a Media Set item directly, or reference a dataset file, are
omitted from object-loading responses. Clients may therefore treat the property as having no
value even though the media appears in Foundry.

In the underlying reference representation, `mediaSetViewItem` is supported; `mediaSetItem`
and `datasetFile` are not currently supported.
