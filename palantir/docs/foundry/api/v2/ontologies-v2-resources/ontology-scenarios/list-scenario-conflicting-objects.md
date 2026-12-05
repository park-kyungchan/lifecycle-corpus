---
title: "List Scenario Conflicting Objects"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-conflicting-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Scenario Conflicting Objects

`GET /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/objects/{objectType}/conflicting`

Operation: `v2.listScenarioConflictingObjects`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Returns the list of objects with edits that conflict with edits to the scenario's base for a specific object
type. A conflict occurs when an object has been edited both within the scenario and on the scenario's base
after the scenario was created. Only objects that the user has permission to view are returned.

Conflict detection takes into account changes that are not reflected in the user-visible object data.
As a result, this endpoint may report false positives. An object may be returned as conflicting even if
its data has not actually changed on the scenario's base.

Each page may be smaller than the requested page size.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/list-scenario-conflicting-objects.json
