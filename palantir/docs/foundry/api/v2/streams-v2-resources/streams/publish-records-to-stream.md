---
title: "Publish Records To Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-records-to-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Publish Records To Stream

`POST /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishRecords`

Operation: `v2.publishRecordsToStream`

Publish a batch of records to the stream. The records will be validated against the stream's schema, and
the batch will be rejected if one or more of the records are invalid.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/publish-records-to-stream.json
