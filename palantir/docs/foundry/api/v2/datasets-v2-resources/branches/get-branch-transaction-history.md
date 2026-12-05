---
title: "Get Branch Transaction History"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/branches/get-branch-transaction-history/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Branch Transaction History

`GET /api/v2/datasets/{datasetRid}/branches/{branchName}/transactions`

Operation: `v2.getBranchTransactionHistory`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Get the Transaction history for the given Dataset. When requesting all transactions, the endpoint returns them in reverse chronological order.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/branches/get-branch-transaction-history.json
