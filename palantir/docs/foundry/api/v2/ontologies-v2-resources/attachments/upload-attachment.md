---
title: "Upload Attachment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/attachments/upload-attachment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Upload Attachment

`POST /api/v2/ontologies/attachments/upload`

Operation: `v2.uploadAttachmentV2`

Upload an attachment to use in an action. Any attachment which has not been linked to an object via
an action within one hour after upload will be removed.
Previously mapped attachments which are not connected to any object anymore are also removed on
a biweekly basis.
The body of the request must contain the binary content of the file and the `Content-Type` header must be `application/octet-stream`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/attachments/upload-attachment.json
