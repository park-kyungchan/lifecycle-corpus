---
title: "Symbol basics"
source_url: "https://www.palantir.com/docs/foundry/api/v2/map-rendering-v2-resources/symbols/symbol-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
---
Loads a PNG format icon with the provided ID, resizing it if requested.
This endpoint has the following features that make it more easily usable from browsers:
  - Respects the If-None-Match etag header, returning 304 if the icon is unchanged.
  - Will use a PALANTIR_TOKEN cookie if no authorization header was provided.
  - Returns Cache-Control and Content-Type headers.
