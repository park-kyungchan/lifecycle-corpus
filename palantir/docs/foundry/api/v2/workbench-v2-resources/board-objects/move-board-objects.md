---
title: "Move Board Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/workbench-v2-resources/board-objects/move-board-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Move Board Objects

`PUT /api/v2/workbench/boards/{boardRid}/objects/move`

Operation: `v2.moveBoardObjects`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Moves Foundry Objects from their current state to a different state on a Workbench Board.
This operation preserves the objects' board item identifiers and edit history, allowing users
to track the objects' progression through workflow states.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:workbench-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/workbench-v2-resources/board-objects/move-board-objects.json
