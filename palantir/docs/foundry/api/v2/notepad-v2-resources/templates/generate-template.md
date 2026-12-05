---
title: "Generate Template"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/templates/generate-template/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Generate Template

`POST /api/v2/notepad/templates/{templateRid}/generate`

Operation: `v2.generateTemplate`

Creates a new GenerationJob. The template generation job will produce new document content by applying 
template parameters to an existing template. If the GenerationJob succeeds, the resulting contents can
be saved as a new Document or exported to a File.

The user must have the api:notepad-write scope to create GenerationJobs. Once created a GenerationJob
is only accessible to the user that created it.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/notepad-v2-resources/templates/generate-template.json
