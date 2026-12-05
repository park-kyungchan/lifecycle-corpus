---
title: "Documentation | Export and Import > Create and export a Bundle"
source_url: "https://www.palantir.com/docs/apollo/export-import/create-export-bundle/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create and export a Bundle

This section will walk through how to build a [Bundle](/docs/apollo/export-import/overview/#core-concepts) that contains Product Release metadata.

Learn more about the [contents of a Bundle](/docs/apollo/export-import/overview/#bundle-contents).

After following these steps, you can transfer the Bundle from your Source Hub to your [Target Hub](/docs/apollo/export-import/overview/) using the proper transfer process for your Hub.

## Prerequisites

### Create an export pipeline

[Export Pipelines](/docs/apollo/export-import/create-pipeline/) define the Product Releases and associated metadata that will be exported from the Source Hub in a Bundle. You can configure data selection rules that define which Product Releases should be included in a Bundle. You can also set a build schedule so Bundles for the Pipeline will be built regularly.

[Learn more about how to create an Export Pipeline.](/docs/apollo/export-import/create-pipeline/)

## Create a bundle

Hover over the **Applications** icon in the left sidebar and then select **Export**.

<img src="./media/sidebar-applications-menu.png" alt="The Applications menu." width=400>

Select a Pipeline from the **All Pipelines** table. Then select **Build Pipeline** to create a new Bundle.

![The Build Pipeline button.](/docs/resources/apollo/export-import/build-pipeline.png)

You can select the name of the Pipeline in the **All Pipelines** table and then select the Bundle you built from the **Bundles** tab to view its contents.

![The Releases in a Bundle are displayed.](/docs/resources/apollo/export-import/bundle-contents.png)

Now, you can download the Bundle by selecting **Download Bundle**. From the Target Hub, you can import the Bundle to unpack its contents and apply the relevant changes.

[Learn more about importing a Bundle to your Target Hub.](/docs/apollo/export-import/import-bundle/)

If you configured a build schedule for your Export Pipeline, Apollo will create Bundles on a regular cadence for you. These will be available to view and download in the **Bundles** tab of the Export Pipeline.
