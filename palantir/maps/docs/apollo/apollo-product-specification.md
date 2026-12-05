Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/apollo-product-specification

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/apollo-product-specification/annotations.md · Documentation | Apollo Product Specification > Annotations · copied 2026-12-05 · 76 lines
  - 13 Label specification · 15 › apollo.palantir.com/status.liveness\_and\_readiness · 25 Annotation specification · 27 › apollo.palantir.com/metadata.environment.id · 37 › apollo.palantir.com/metadata.entity.id · 48 › apollo.palantir.com/metadata.product.name · 58 › apollo.palantir.com/metadata.product.group · 68 › apollo.palantir.com/metadata.product.version
- palantir/docs/apollo/apollo-product-specification/apollo-product-spec-definition.md · Documentation | Apollo Product Specification > The Apollo Product Specification · copied 2026-12-05 · 30 lines
  - 26 Declaring product traits
- palantir/docs/apollo/apollo-product-specification/container-images.md · Documentation | Products and Packaging > Container Images · copied 2026-12-05 · 60 lines
  - 13 Publishing Images · 40 Specifying container images in the manifest extension · 44 › Example Usage · 58 Best practice: Base image reuse
- palantir/docs/apollo/apollo-product-specification/health.md · Documentation | Observability > Health · copied 2026-12-05 · 216 lines
  - 17 Version 2.0 · 21 › Requirements for custom health checks · 109 › Replica Health · 127 › Implementation · 138 › Status Metadata
- palantir/docs/apollo/apollo-product-specification/manifest.md · Documentation | Products and Packaging > The Product Manifest · copied 2026-12-05 · 38 lines
  - 20 Example · 29 Manifest Extensions · 34 Metadata Visibility
- palantir/docs/apollo/apollo-product-specification/product-dependencies.md · Documentation | Products and Packaging > Product Release Dependencies · copied 2026-12-05 · 61 lines
  - 27 Version Compatibility · 42 Optional Dependencies · 54 Install ordering
- palantir/docs/apollo/apollo-product-specification/product-incompatibilities.md · Documentation | Products and Packaging > Product Release Incompatibilities · copied 2026-12-05 · 54 lines
  - 38 Version Incompatibility · 52 Product Type
- palantir/docs/apollo/apollo-product-specification/product-types.md · Documentation | Products and Packaging > Product Types · copied 2026-12-05 · 23 lines
  - 15 Supported Product Types · 17 › Assets · 21 › Helm Charts
- palantir/docs/apollo/apollo-product-specification/product-versions.md · Documentation | Products and Packaging > Product Versions · copied 2026-12-05 · 106 lines
  - 13 Orderable version strings · 31 › Ordering · 86 › Version matchers · 96 Non-orderable version strings
