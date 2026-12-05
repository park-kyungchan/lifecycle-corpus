---
title: "Documentation | Pipeline management > Bulk migrate pipelines"
source_url: "https://www.palantir.com/docs/foundry/pipeline-builder/bulk-migrate-pipelines/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bulk migrate pipelines in Pipeline Builder

Use bulk migrations in Pipeline Builder to create and run migrations at the pipeline, project, or enrollment level. By migrating multiple pipelines in a single workflow, you can reduce repetitive manual work, simplify maintenance, and keep pipeline configurations consistent.

A bulk migration does not change pipelines directly. Instead, it creates a [proposal](/docs/foundry/pipeline-builder/branches-overview/) for each eligible pipeline. Review and merge each proposal to apply the changes to the pipeline's **main** branch.

Pipeline Builder supports the following bulk migrations:

* Migrate standard batch pipelines to [faster pipelines](/docs/foundry/building-pipelines/create-faster-pipeline-pb/)
* Replace models in bulk in **Use LLM** nodes and [`Text to embeddings`](/docs/foundry/pipeline-builder/pipeline-builder-aip/#text-to-embeddings) expressions

## Required permissions

You need the following permissions for the migration scope you select:

* **Projects:** `Edit` permission on each selected project.
* **Pipelines:** `Edit` permission on each selected pipeline.
* **All in enrollment:** Permission to run enrollment-wide migrations, which enrollment administrators have by default.

## Configure a bulk migration

To configure a bulk migration in Pipeline Builder, follow the steps below:

1. From the Pipeline Builder [landing page](/docs/foundry/pipeline-builder/navigation/#landing-page), select the **Migrate** tab in the top bar. <br><br>
   ![The Migrate tab is highlighted in Pipeline Builder above a list of pipeline migrations and their statuses.](/docs/resources/foundry/pipeline-builder/pipeline-builder-bulk-migrations.png) <br><br>
2. On the **Migrate pipelines** page, select **Create migration**. Migration names are visible to all users in the enrollment, but users can only view resources they have permission to access. <br><br>
   ![The Create migration button is highlighted on the Migrate tab in Pipeline Builder.](/docs/resources/foundry/pipeline-builder/pipeline-builder-create-migration.png) <br><br>
3. In the migration configuration menu, enter a **Name** for the migration or keep the default name. <br><br>
   ![The migration configuration menu shows the migration name, migration types, and options to select projects or individual pipelines.](/docs/resources/foundry/pipeline-builder/pipeline-builder-configure-migration.png) <br><br>

Next, select a migration **Type** and complete the steps for that type:

* **Convert to Faster:** [Migrate to faster pipelines](#migrate-to-faster-pipelines)
* **Replace model:** [Replace models](#replace-models)

## Migrate to faster pipelines

Before you create a migration, review the [known limitations of faster pipelines](/docs/foundry/building-pipelines/create-faster-pipeline-pb/#known-limitations). Unlike [converting a single pipeline](/docs/foundry/building-pipelines/create-faster-pipeline-pb/#convert-between-faster-and-standard-batch-pipelines), a bulk migration creates a proposal for each compatible pipeline and skips pipelines that are not compatible.

1. In the migration configuration menu, select **Convert to Faster**. <br><br>
   ![The Convert to Faster migration type is highlighted in the migration configuration menu, with one project selected.](/docs/resources/foundry/pipeline-builder/pipeline-builder-convert-to-faster.png) <br><br>
2. Under **Select pipelines**, choose a migration scope:

   * **Projects:** Include all pipelines in one or more projects, including pipelines in their folders.
   * **Pipelines:** Select individual pipelines to include.
   * **All in enrollment:** Include all pipelines in your enrollment.

   For this example, select **Projects** and add the projects containing the pipelines you want to migrate. <br><br>
   ![The Projects option, the plus icon for adding a project, and the selected project are highlighted in the migration configuration menu.](/docs/resources/foundry/pipeline-builder/pipeline-builder-select-migration-projects.png) <br><br>
3. Select **Create migration** at the bottom right of the menu to open the migration details. To filter pipelines by status, use the **Show all pipelines** dropdown menu to the right of the search bar. For definitions of each pipeline status and reasons pipelines may be skipped, see [Pipeline statuses](#pipeline-statuses). <br><br>
   ![The migration details view shows three pipelines with successful proposal generation, one skipped pipeline, and links to view the generated proposals.](/docs/resources/foundry/pipeline-builder/pipeline-builder-migration-proposal-results.png) <br><br>
4. When a proposal is available, select **View proposal** beside the pipeline. You can review proposals while the migration continues processing other pipelines. <br><br>
   ![The View proposal links are highlighted beside pipelines with successful proposal generation in the migration details view.](/docs/resources/foundry/pipeline-builder/pipeline-builder-view-migration-proposals.png) <br><br>
   Learn how to [review and approve pipeline changes](/docs/foundry/pipeline-builder/branches-approve-a-change/).

## Replace models

1. In the migration configuration menu, select **Replace model**. <br><br>
   ![The Replace model migration type is highlighted in the migration configuration menu, with model mapping fields displayed below it.](/docs/resources/foundry/pipeline-builder/pipeline-builder-replace-model.png) <br><br>
2. Select the current model in the left dropdown menu and its replacement in the right dropdown menu. To replace additional models in the same migration, select **Add mapping**. <br><br>
   ![The model mapping fields are highlighted, showing the current model on the left and its replacement on the right.](/docs/resources/foundry/pipeline-builder/pipeline-builder-configure-model-mapping.png) <br><br>
3. Follow steps 2–4 in [Migrate to faster pipelines](#migrate-to-faster-pipelines) to select a scope, create the migration, and review its proposals.

## Cancel a migration

If you need to cancel a running migration, for example because you created it with the wrong configuration, select the stop icon beside the progress indicator. Processing winds down after cancellation, and proposals already created remain available for review.

## Pipeline statuses

The migration details view shows a status for each pipeline that indicates whether its proposal was created.

| Status | Description |
|---|---|
| **Not started** | Processing has not started for this pipeline. |
| **In progress** | Processing is underway, and a final outcome has not been recorded. |
| **Success** | A migration proposal was created. Review and merge the proposal to apply the changes. |
| **Failed** | An error occurred while checking the pipeline or preparing its proposal. |
| **Skipped** | The migration does not apply to this pipeline. See the conditions below for each migration type. |
| **Canceled** | Processing was canceled before a final outcome was recorded. |

The conditions for skipping a pipeline depend on the migration type:

* **Convert to Faster:** The pipeline is skipped if it is not a standard batch pipeline, such as a pipeline that already uses faster pipelines, or if it does not pass the [faster conversion compatibility checks](/docs/foundry/building-pipelines/create-faster-pipeline-pb/#convert-between-faster-and-standard-batch-pipelines).
* **Replace model:** The pipeline is skipped if it does not use any of the source models in the mapping, such as when those models have already been replaced.

:::callout{theme="neutral"}
Support for additional migration types is planned for future releases.
:::
