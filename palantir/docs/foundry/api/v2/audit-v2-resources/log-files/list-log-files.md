---
title: "List Log Files"
source_url: "https://www.palantir.com/docs/foundry/api/v2/audit-v2-resources/log-files/list-log-files/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Log Files

`GET /api/v2/audit/organizations/{organizationRid}/logFiles`

Operation: `v2.listLogFiles`

Lists all LogFiles.

This is a paged endpoint. Each page may be smaller or larger than the requested page size. However, it is guaranteed that if there are more results available, the `nextPageToken` field will be populated. To get the next page, make the same request again, but set the value of the `pageToken` query parameter to be value of the `nextPageToken` value of the previous response. If there is no `nextPageToken` field in the response, you are on the last page.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:audit-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/audit-v2-resources/log-files/list-log-files.json
