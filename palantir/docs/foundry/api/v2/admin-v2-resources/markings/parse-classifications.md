---
title: "Parse Classifications"
source_url: "https://www.palantir.com/docs/foundry/api/v2/admin-v2-resources/markings/parse-classifications/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Parse Classifications

`POST /api/v2/admin/markings/parseClassifications`

Operation: `v2.parseClassifications`

Parses classification marking strings (e.g. `MTS//MNF`) into their component marking IDs.
Strings that cannot be parsed are returned in `errors` with a human-readable message.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:admin-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/admin-v2-resources/markings/parse-classifications.json
