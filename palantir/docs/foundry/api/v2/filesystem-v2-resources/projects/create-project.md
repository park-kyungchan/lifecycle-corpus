---
title: "Create Project"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/projects/create-project/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Create Project

`POST /api/v2/filesystem/projects/create`

Operation: `v2.createProject`

Creates a new Project.

Note that third-party applications using this endpoint via OAuth2 cannot be associated with an
Ontology SDK as this will reduce the scope of operations to only those within specified projects.
When creating the application, select "No, I won't use an Ontology SDK" on the Resources page.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/projects/create-project.json
