---
title: "List Children Of Folder"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/folders/list-children-of-folder/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Children Of Folder

`GET /api/v2/filesystem/folders/{folderRid}/children`

Operation: `v2.listChildrenOfFolder`

List all child resources of the Folder.

This is a paged endpoint. The page size will be limited to 2,000 results per page. If no page size is
provided, this page size will also be used as the default.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/folders/list-children-of-folder.json
