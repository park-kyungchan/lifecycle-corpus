---
title: "Documentation | Example media workflows > Display and annotate spreadsheets"
source_url: "https://www.palantir.com/docs/foundry/media-sets-advanced-formats/display-annotate-spreadsheets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Display and annotate spreadsheets

Spreadsheets with a consistent table structure are well suited to normalization into datasets. To normalize spreadsheets into datasets, use Pipeline Builder's [Extract rows from an Excel file](/docs/foundry/pipeline-builder/functions-index/#extract-rows-from-an-excel-file) transform, the [Microsoft Excel connector](/docs/foundry/available-connectors/microsoft-excel/), or [Transforms Excel Parser](/docs/foundry/microsoft-excel/transforms-excel-parser/).

Spreadsheet media sets preserve each `.xlsx` file and support workflows where file structures vary or the original spreadsheet must remain the source of truth. This guide shows how to import spreadsheet files, create objects and extract their contents in Pipeline Builder, and configure display and annotation in Workshop.

Review the [supported spreadsheet formats and restrictions](/docs/foundry/media-sets-advanced-formats/media-overview/#supported-media-set-schemas) before importing files.

## Prerequisites

Before you begin, ensure you have:

* Permissions to create media sets in the folder where you want to work.
* Permissions to create and deploy a [Pipeline Builder](/docs/foundry/pipeline-builder/overview/) pipeline.
* Permissions to create action types in your Ontology. See [ontology permissions](/docs/foundry/object-permissioning/ontology-permissions/) for more information.

## Part 1: Import spreadsheet files

To create and populate the media set:

1. Navigate to the folder where you want to create the media set. Select **New > Media set**. <br><br>
   ![The New media set option in a Foundry folder.](/docs/resources/foundry/media-sets-advanced-formats/add-new-media-set.png) <br><br>

2. Enter a name for the media set and select **Spreadsheet** as the media type. Choose a [transaction policy](/docs/foundry/media-sets-advanced-formats/media-set-settings/#transaction-policies), then select **Create media set**.

3. Add one or more `.xlsx` files to the media set. <br><br>
   ![Three spreadsheet files in a media set.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-files-in-media-set.png) <br><br>
   Once added, the **Spreadsheet** media items include metadata such as the author, title, and size. Select a file to preview its sheets and cells in Foundry.

## Part 2: Create objects from spreadsheet files

Create a batch pipeline to make each spreadsheet available as an object:

1. From the media set, select **All actions > Create new pipeline**. <br><br>
   ![The Create new pipeline option in the All actions menu.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-media-set-all-actions-create-pipeline.png) <br><br>
2. From the media set node, select **Add output**. <br><br>
   ![The Add output option for a spreadsheet media set node.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-media-set-add-output.png) <br><br>
3. Select **New object type**. <br><br>
   ![The New object type output option.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-media-set-output-object.png) <br><br>
4. Enter a name for the object type, such as `Spreadsheet`. Keep the `media reference` property mapped and set `media item RID` as the primary key. <br><br>
   ![An object type output configured for spreadsheet media items.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-object-configuration.png) <br><br>
5. [Save and deploy the pipeline](/docs/foundry/pipeline-builder/outputs-deliver-pipeline/).

### Extract cell contents

To process cell contents in a separate tabular branch of the pipeline:

1. Select the media set node, then select **Transform**.
2. Search for and select [**Extract content from spreadsheets in JSON**](/docs/foundry/pipeline-builder/functions-index/#extract-content-from-spreadsheets-in-json).
3. Set **Media reference** to the `media reference` column. Configure **Output fields** and **Error handling** as needed, then select **Apply**.

The output is a map keyed by sheet name. Each value contains the selected **Table** and **Merged cells** fields. Continue transforming the extracted content or add it to a pipeline output.

## Part 3: Create an annotation object type and action

This example is illustrative. Because your Ontology is customized to your data, the object and action types referenced below may not exist in your enrollment. Create equivalents that match your data model.

Annotations are stored as objects. In Ontology Manager, create an annotation object type with the following properties:

* A primary key, such as an `annotation ID` string
* A `sheet name` string
* A `cell range` string in the [JSON format returned by the Spreadsheet Display widget](/docs/foundry/workshop-widgets/spreadsheet-display/#configuration-options)
* A link to the `Spreadsheet` object type, so annotations can be filtered to the displayed spreadsheet

Cell ranges are zero-indexed, so cell A1 is `(0,0)`.

Create an [action](/docs/foundry/workshop/actions-use/) that creates an annotation object. Add parameters for the sheet name, cell range, and current spreadsheet object. Map these parameters to the corresponding properties and link, and populate the annotation primary key.

## Part 4: Display and annotate spreadsheets in Workshop

To build the Workshop module:

1. From the deployed object output, select **Create Workshop module**. <br><br>
   ![The Create Workshop module option on a deployed object output.](/docs/resources/foundry/media-sets-advanced-formats/spreadsheet-create-workshop.png) <br><br>

2. Add an [**Object List**](/docs/foundry/workshop-widgets/object-list/) or [**Object Table**](/docs/foundry/workshop-widgets/object-table/) widget and a **Spreadsheet Display** widget to the module.

3. In the **Spreadsheet Display** widget, set **Object set with a single object** to the active object from the list or table. Set **Spreadsheet media reference property** to the `media reference` property created in Part 2.

4. Enable **Spreadsheet annotations**, add an annotation layer, and configure the following inputs:

   * **Annotation layer name:** Enter a name for the layer.
   * **Object set:** Select the annotation object set and filter it to the active spreadsheet object.
   * **Sheet name property:** Select the `sheet name` property.
   * **Cell range property:** Select the `cell range` property.

5. Under **Configure Interactions**, add an interaction and select the action created in Part 3. Map the widget-provided **Sheet Name** and **Selected Cell Range** values to the corresponding action parameters. Map the active spreadsheet object to the link parameter.

You can now select a cell range and run the action to save an annotation. For all configuration options, see [Spreadsheet Display widget](/docs/foundry/workshop-widgets/spreadsheet-display/).
