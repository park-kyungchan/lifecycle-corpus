---
title: "Add Board Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/workbench-v2-resources/board-objects/add-board-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Add Board Objects

`PUT /api/v2/workbench/boards/{boardRid}/objects/add`

Operation: `v2.addBoardObjects`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Adds Foundry Objects to a Workbench Board. This operation links the objects to the board,
allowing them to be tracked within the board's workflow. If no state is specified, the objects
will be placed in the board's default state (first column).


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/workbench-v2-resources/board-objects/add-board-objects.json
