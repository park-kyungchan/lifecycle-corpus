---
title: "List Scenario Edited Links"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-links/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Edited Links

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/objects/{objectType}/links/{linkType}/edited`

Operation: `v2.listScenarioEditedLinks`

Returns the list of edited links within a given scenario for a specific object type and link type, grouped
by source object. Only works for many-to-many link types. Only links where the user has permission to view
both objects are returned.

Each page may be smaller than the requested page size.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-links.json
