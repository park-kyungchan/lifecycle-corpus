---
title: "Reset Stream"
source_url: "https://www.palantir.com/docs/foundry/api/v2/streams-v2-resources/streams/reset-stream/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Reset Stream

`POST /api/v2/streams/datasets/{datasetRid}/streams/{streamBranchName}/reset`

Operation: `v2.resetStream`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Reset the stream on the given dataset branch, clearing the existing records and allowing new configurations
to be applied.

To change the stream settings without clearing the records, update the stream settings in-platform.

This will create a new stream view (as seen by the change of the `viewRid` on the branch),
which will be the new stream view that will be written to for the branch.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:streams-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/streams-v2-resources/streams/reset-stream.json
