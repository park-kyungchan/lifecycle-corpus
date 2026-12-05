---
title: "Documentation | Products and Packaging > The Product Manifest"
source_url: "https://www.palantir.com/docs/apollo/apollo-product-specification/manifest/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# The Product Release Manifest

Every Apollo Product Release **must** include a `manifest.yml` file.
This manifest includes immutable information about a Product, and **must** include the following top-level fields:

* `product-type`: the [Product's type](/docs/apollo/apollo-product-specification/product-types/).
* `product-group`: The Product's [maven coordinate ↗](https://maven.apache.org/pom.html#Maven_Coordinates)'s group ID.
* `product-name`: The Product's [maven coordinate ↗](https://maven.apache.org/pom.html#Maven_Coordinates)'s artifact ID.
* `product-version`: The Product's [maven coordinate ↗](https://maven.apache.org/pom.html#Maven_Coordinates)'s version.
  * The product version **must** conform to the Apollo [product version specification](/docs/apollo/apollo-product-specification/product-versions/).

## Example

```yaml
product-type: service.v1
product-group: com.palantir.apollo
product-name: apollo-catalog
product-version: 1.2.3
```

## Manifest Extensions

A Product Release manifest may also include *extensions* describing a Product's *immutable* characteristics.
The [Apollo Product Specification](/docs/apollo/apollo-product-specification/apollo-product-spec-definition/) documents the manifest extensions supported by the Apollo Platform.

## Metadata Visibility

Workload metadata, non-exhaustively including manifest's `product-group` and `product-name`, container image names and tags, and other resource identifiers, could be visible to Palantir employees and environment administrators through logging and operational telemetry for purposes such as monitoring and troubleshooting.

You should avoid embedding sensitive information in metadata fields and instead store sensitive values in [Apollo Secrets](/docs/apollo/managing-secrets/overview/).
