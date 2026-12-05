---
title: "Documentation | Export Pipelines > Target Hub versions"
source_url: "https://www.palantir.com/docs/apollo/export-import/target-hub-versions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Target Hub versions

If your Pipeline environment metadata is out-of-sync with the actual state in your Target Hub, you can update your Pipeline to reflect the true state. This can lead to smaller Bundles and ensures Releases are exported based on valid upgrade paths. You can use the [Bundle preview](/docs/apollo/export-import/bundle-preview/) to accurately view potential upgrade blockers on your Source Hub.

## Prerequisites

You must have an incremental Export Pipeline that exports Environments to use Target Hub versions. [Learn more about creating Export Pipelines](/docs/apollo/export-import/create-pipeline/#build-settings).

You must have built a Bundle on your Pipeline to edit Target Hub versions.

## Edit Target Hub versions

You can edit Target Hub versions per Entity or in bulk using JSON.

### Sync Target Hub and Source Hub pipeline state

On your Target Hub, navigate to your Environment page. Select **Actions** > **Download Entities** > **as JSON**.

![The Environment actions menu showing the download Entities as JSON option.](/docs/resources/apollo/export-import/environment-copy-as-json.png)

Download the JSON, and upload it into your Pipeline.

![The interface to paste JSON for Target Hub versions.](/docs/resources/apollo/export-import/target-hub-versions-paste-json.png)

Future Bundles will be built based off these updated versions.

![The view showing updated Target Hub versions.](/docs/resources/apollo/export-import/target-hub-versions-view.png)
