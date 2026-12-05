---
title: "Execute Query"
source_url: "https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/queries/execute-query/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Execute Query

`POST /api/v2/ontologies/{ontology}/queries/{queryApiName}/execute`

Operation: `v2.executeQueryV2`

Executes a Query using the given parameters. By default, the latest version of the Query is executed. 
The latest version is the one that was most recently published, which may be a pre-release version.

Optional parameters do not need to be supplied.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:ontologies-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/ontologies-v2-resources/queries/execute-query.json
