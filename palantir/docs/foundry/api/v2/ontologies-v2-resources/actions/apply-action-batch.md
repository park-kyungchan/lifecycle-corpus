---
title: "Apply Action Batch"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action-batch/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Apply Action Batch

`POST /api/v2/ontologies/{ontology}/actions/{action}/applyBatch`

Operation: `v2.applyActionBatchV2`

Applies multiple actions (of the same Action Type) using the given parameters.

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Up to 20 actions may be applied in one call. Actions that only modify objects in Object Storage v2 and do not
call Functions may receive a higher limit.

Omitted parameters use their configured [default values](/docs/foundry/action-types/parameters-default-value/).
Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
Omitting that parameter does not by itself preserve the property's existing value.

Note that [notifications](/docs/foundry/action-types/notifications/) are not currently supported by this endpoint.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action-batch.json
