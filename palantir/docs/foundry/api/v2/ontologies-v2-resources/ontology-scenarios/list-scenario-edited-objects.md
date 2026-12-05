---
title: "List Scenario Edited Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Edited Objects

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/objects/{objectType}/edited`

Operation: `v2.listScenarioEditedObjects`

Returns the list of objects that have been edited within a given scenario for a specific object type.
Only objects that the user has permission to view are returned.

Each page may be smaller than the requested page size.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-objects.json
