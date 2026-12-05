---
title: "List Scenario Edited Object Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-object-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Edited Object Types

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/objectTypes/edited`

Operation: `v2.listScenarioEditedObjectTypes`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Returns the list of object type API names that have been modified within a given scenario.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-object-types.json
