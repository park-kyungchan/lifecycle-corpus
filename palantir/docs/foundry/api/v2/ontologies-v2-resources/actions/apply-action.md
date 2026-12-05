---
title: "Apply Action"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Apply Action

`POST /api/v2/ontologies/{ontology}/actions/{action}/apply`

Operation: `v2.applyActionV2`

Applies an action using the given parameters. 

Changes to objects or links stored in Object Storage V1 are eventually consistent and may take some time to be visible.
Edits to objects or links in Object Storage V2 will be visible immediately after the action completes.

Note that a 200 HTTP status code only indicates that the request was received and processed by the server. 
See the validation result in the response body to determine if the action was applied successfully.

Omitted parameters use their configured [default values](/docs/foundry/action-types/parameters-default-value/).
Without a configured default, omitted scalar parameters resolve to null and list parameters resolve to empty lists.
Passing null explicitly does not use the parameter's default value. The resolved values must pass action validation.

For rules-based actions, a property edit configured to use a parameter writes the resolved parameter value.
Omitting that parameter does not by itself preserve the property's existing value.


Third-party applications using this endpoint via OAuth2 must request the following operation scopes: `api:ontologies-read api:ontologies-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action.json
