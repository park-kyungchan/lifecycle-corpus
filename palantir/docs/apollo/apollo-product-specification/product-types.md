---
title: "Documentation | Products and Packaging > Product Types"
source_url: "https://www.palantir.com/docs/apollo/apollo-product-specification/product-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Product Types

Product types dictate how Apollo interprets a product's distribution and manages a product's deployment.
Apollo supports different features of deployment by product type.
Product types are declared in a Product's [Manifest](/docs/apollo/apollo-product-specification/manifest/).

## Supported Product Types

### Assets

Apollo interprets Products with the `asset.v1` product type as an arbitrary set of files.

### Helm Charts

Apollo interprets Products with the `helm.v1` product type as [Helm Chart ↗](https://helm.sh/) distributions.
