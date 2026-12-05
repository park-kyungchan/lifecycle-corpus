---
title: "Export Job basics"
source_url: "https://www.palantir.com/docs/foundry/api/v2/notepad-v2-resources/export-jobs/export-job-basics/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is pageProps.page.content.markdown of the API reference page as the publisher serves it, nothing rewritten."
---
ExportJobs are used to export content from notepad documents. After creating an ExportJob, the client should
monitor job status by getting the ExportJob and inspecting the 'status' property. If an ExportJob succeeds,
the client can download the exported content as a File.

ExportJobs are temporary resources intended for immediate use after creation; they must be used within
seven days. If an ExportJob cannot be found after seven days, it may have been deleted automatically.

The user must have export permissions on the export source to create an ExportJob. Once created an ExportJob
is only accessible to the user that created it.
