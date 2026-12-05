---
title: "Documentation | Export Pipelines > Bundle preview"
source_url: "https://www.palantir.com/docs/apollo/export-import/bundle-preview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bundle preview

Bundle previews allow you to view the contents of a Bundle before building it. This helps you validate your Pipeline configuration, review the resources that will be exported, and identify any potential issues before initiating a full build.

## Prerequisites

You must have an Export Pipeline to use Bundle preview. [Learn more about creating Export Pipelines](/docs/apollo/export-import/create-pipeline/#build-settings) with Bundle preview enabled.

## Preview a Bundle

A Bundle preview will be automatically generated in the following scenarios:

* After a Bundle is created: Once a Bundle has been built, a preview for the next Bundle will be generated automatically.
* When Pipeline settings change: If you modify the Pipeline configuration, a new preview will be generated to reflect the updated settings.
* Manually: You can manually trigger a preview at any time by selecting **Refresh preview** in the Bundle preview view.

The Bundle preview will appear directly in your Pipeline view:

![Bundle preview in pipeline view](/docs/resources/apollo/export-import/bundle-preview-view.png)
