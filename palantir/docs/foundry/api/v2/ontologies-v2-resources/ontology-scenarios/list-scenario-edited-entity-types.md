---
title: "List Scenario Edited Entity Types"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-entity-types/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Edited Entity Types

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/editedEntityTypes`

Operation: `v2.listScenarioEditedEntityTypes`

Returns the object types and link types that have been modified within a given scenario.

The response contains the list of object type API names that have been modified, and the list of
many-to-many link types that have been modified, grouped by their source object type. One-to-many
link type edits are surfaced as object edits on the object type that owns the foreign key property.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-edited-entity-types.json
