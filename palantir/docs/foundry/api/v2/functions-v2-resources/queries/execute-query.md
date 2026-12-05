---
title: "Execute Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/functions-v2-resources/queries/execute-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Query

`POST /api/v2/functions/queries/{queryApiName}/execute`

Operation: `v2.executeQuery`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Executes a Query and returns the result as a single JSON object. By default, this executes
the highest semantic version of the query, excluding pre-release versions. To resolve the
most recently published version instead, including pre-release versions, set
`latestVersionResolution` to `PUBLISH_TIME`.

This endpoint executes global (non-ontology-scoped) query functions. For ontology-scoped
functions, use the equivalent endpoint under
`/v2/ontologies/{ontology}/queries/{queryApiName}/execute`. For streaming or incremental
result delivery, use `streamingExecute`.

Entry-set, object, and interface-object values and object-set inputs are not supported; use `executeAsync`.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:functions-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/functions-v2-resources/queries/execute-query.json
