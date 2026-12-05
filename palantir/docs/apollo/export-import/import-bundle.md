---
title: "Documentation | Export and Import > Import a Bundle"
source_url: "https://www.palantir.com/docs/apollo/export-import/import-bundle/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Import a bundle

This section will walk through how to import a [Bundle](/docs/apollo/export-import/overview/#core-concepts) to a Target Hub.

Before following this guide, you should [create and export a Bundle](/docs/apollo/export-import/create-export-bundle/) from your Source Hub. You should also transfer the Bundle to the Target Hub environment using the appropriate transfer process.

## Import the bundle

To import a Bundle, hover over the **Applications** icon in the left sidebar and select **Import**.

<img src="./media/sidebar-applications-menu.png" alt="The Applications menu." width=400>

If there is no Bundle transfer in progress, you can import a new Bundle by selecting **Upload a Bundle** from the **Actions** dropdown. You can also drag and drop a Bundle or select **choose from your computer**.

![The import Bundle interface showing upload options.](/docs/resources/apollo/export-import/import-bundle.png)

Choose the Bundle file, then select **Upload Bundle**. Bundles are processed asynchronously, and their contents will be made available over time in the Target Hub.

<img src="./media/bundle-upload-menu.png" alt="The form to select a Bundle file and upload a Bundle." width=400>

You can view the import history for the Export Pipeline by navigating to the **History** tab and choosing the Pipeline from the dropdown.

Select a Bundle version to view the import progress.

![A completed Bundle upload.](/docs/resources/apollo/export-import/successful-bundle-import.png)

If a Bundle import was not successful, you can select **View details** to view the import stage that failed.

![Details for a failed Bundle import.](/docs/resources/apollo/export-import/failed-bundle-import.png)

## Change requests on Environment import

When a Bundle contains Environment changes, Apollo creates a change request to review the changes before they are applied. Some changes, such as modifications to network security rules, require manual approval. You can view the approval status of each Bundle from the import history.

[Learn more about change requests on Environment import.](/docs/apollo/export-import/change-requests-on-environment-import/)
