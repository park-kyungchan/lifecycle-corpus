Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/apollo/; do not edit it by hand.

# Docs map: apollo/managing-products

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/apollo/managing-products/create-a-new-product.md · Documentation | Managing Products > Create a new Product · copied 2026-12-05 · 46 lines
  - 13 Step 1: Choose the Product ID · 21 Step 2: Set roles · 35 Step 3: Create a Product Release
- palantir/docs/apollo/managing-products/delete-product-and-product-release.md · Documentation | Managing Products > Deleting Products and Releases · copied 2026-12-05 · 47 lines
  - 17 Deleting Product Releases · 29 Deleting Products
- palantir/docs/apollo/managing-products/overview.md · Documentation | Managing Products > Overview · copied 2026-12-05 · 11 lines
- palantir/docs/apollo/managing-products/product-display-metadata.md · Documentation | Managing Products > Edit Product display metadata · copied 2026-12-05 · 21 lines
- palantir/docs/apollo/managing-products/product-maintenance-window.md · Documentation | Managing Products > Product maintenance windows · copied 2026-12-05 · 20 lines
  - 15 Defining Product maintenance windows
- palantir/docs/apollo/managing-products/publishing-helm-charts.md · Documentation | Managing Products > Creating Helm chart Releases · copied 2026-12-05 · 292 lines
  - 16 Product publishing workflow · 50 Use the Apollo CLI · 52 › Prerequisites · 104 › Package a Helm chart for Apollo · 119 › Create an Apollo Product tarball · 167 › Server-side apply · 189 › Setting dependencies across Product Releases · 243 › Optional dependencies · 247 › Artifacts Manifest extension · 251 › Access token · 257 › Publish your Helm Chart to Apollo
- palantir/docs/apollo/managing-products/ramped-rollouts.md · Documentation | Managing Products > Ramped rollouts · copied 2026-12-05 · 80 lines
  - 26 Configuring rollout windows · 38 How ramped rollouts work · 56 Modifying ramped rollout configuration during an active rollout · 67 Considerations for canary stages and Hub configuration · 73 Best practices for ramped rollouts
- palantir/docs/apollo/managing-products/tracking-product-releases.md · Documentation | Managing Products > Tracking Product Releases · copied 2026-12-05 · 99 lines
  - 15 Promotion pipeline · 25 › Release Channel nodes · 37 › Transition nodes · 47 Promotion evaluation status · 51 › Evaluating status · 61 › Paused status · 77 › Promoted successfully status · 89 › Recalled status
