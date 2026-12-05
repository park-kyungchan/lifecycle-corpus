---
title: "Publish Binary Record To Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/publish-binary-record-to-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Publish Binary Record To Stream

`POST /api/v2/highScale/streams/datasets/{datasetRid}/streams/{streamBranchName}/publishBinaryRecord`

Operation: `v2.publishBinaryRecordToStream`

Publish a single binary record to the stream. The stream's schema must be a single binary field.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/publish-binary-record-to-stream.json
