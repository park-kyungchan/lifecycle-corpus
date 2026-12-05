---
title: "Rebase Ontology Scenario"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/rebase-ontology-scenario/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Rebase Ontology Scenario

`POST /api/v2/ontologies/{ontology}/scenarios/{scenarioRid}/rebase`

Operation: `v2.rebaseOntologyScenario`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Rebases all object types edited within the scenario onto the latest data from the scenario's base.
Rebasing may also cause other scenarios with edits to the same object types on the same base to observe
the updated base data. The caller must have permission to edit the scenario.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/ontology-scenarios/rebase-ontology-scenario.json
