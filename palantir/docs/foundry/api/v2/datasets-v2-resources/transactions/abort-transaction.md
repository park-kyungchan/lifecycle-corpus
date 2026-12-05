---
title: "Abort Transaction"
source_url: "https://www.palantir.com/docs/foundry/api/v2/datasets-v2-resources/transactions/abort-transaction/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Abort Transaction

`POST /api/v2/datasets/{datasetRid}/transactions/{transactionRid}/abort`

Operation: `v2.abortTransaction`

Aborts an open Transaction. File modifications made on this Transaction are not preserved and the Branch is
not updated.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:datasets-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/datasets-v2-resources/transactions/abort-transaction.json
