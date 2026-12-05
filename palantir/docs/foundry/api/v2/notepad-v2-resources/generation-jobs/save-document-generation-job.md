---
title: "Save Document Generation Job"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/save-document-generation-job/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Save Document Generation Job

`POST /api/v2/notepad/templates/{templateRid}/generationJobs/{generationJobRid}/saveDocument`

Operation: `v2.saveDocumentGenerationJob`

Save generated content as a new notepad document. This is only possible if the GenerationJob succeeded.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:notepad-write`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/save-document-generation-job.json
