---
title: "Generation Job basics"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/generation-jobs/generation-job-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
---
GenerationJobs are used to generate content from templates. After creating a GenerationJob, the client should
monitor job status by getting the GenerationJob and inspecting the 'status' property. If a GenerationJob
succeeds, the client can save the generated content as a new Document or export it via an ExportJob.

GenerationJobs are temporary resources intended for immediate use after creation; they must be used within
one hour. If a GenerationJob cannot be found after one hour, it may have been deleted automatically.
