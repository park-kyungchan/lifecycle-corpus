---
title: "Documentation | Pipeline management > Subgraphs"
source_url: "https://www.palantir.com/docs/foundry/pipeline-builder/subgraphs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Subgraphs in Pipeline Builder

The subgraph feature in Pipeline Builder lets you package one or more transforms into a reusable block. You can then apply that block anywhere in a pipeline without rebuilding the logic each time. Each place you apply a subgraph is an instance of it. Subgraphs offer several benefits:

* **Reuse logic:** Package complex logic and apply it across multiple locations in your pipeline or across branches.
* **Reduce duplication:** Update a subgraph once to affect all its instances.
* **Simplify pipelines:** Replace long chains of nodes with a single subgraph node, making graphs easier to read and maintain.

![The pipeline graph shows Classes, Grades, and Students connected to a subgraph whose outputs feed datasets for class popularity, teacher popularity, and class rank.](/docs/resources/foundry/pipeline-builder/subgraph-pipeline-inputs-outputs.png)

This guide covers how to:

* [Create a new subgraph from scratch](#create-a-new-subgraph-from-scratch)
* [Create a subgraph from existing nodes](#create-a-subgraph-from-existing-nodes)
* [Add a subgraph to your pipeline](#add-a-subgraph-to-your-pipeline)

## Create a new subgraph from scratch

You create and manage subgraphs from the **Reusables** menu.

1. In Pipeline Builder, open the pipeline in which you want to define the subgraph.
2. At the top of the graph, select **Reusables**, then select **Subgraphs**. <br><br>
   ![The Reusables menu is expanded in Pipeline Builder with the Subgraphs option highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-reusables-subgraphs-option.png) <br><br>
3. In the **Subgraphs** window, select **Add custom subgraph**. <br><br>
   ![The Subgraphs window lists existing subgraphs with the Add custom subgraph button highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-add-custom-subgraph-button.png) <br><br>

### Configure the subgraph inputs

:::callout{theme="neutral"}
Inputs in the subgraph editor work differently from inputs in the main Pipeline Builder graph. A subgraph input defines the columns the subgraph requires. An empty subgraph input is valid and means no columns are required. If your subgraph requires columns, you must map each one to a compatible column in the main graph when you apply the subgraph to your pipeline.
:::

1. Select the **Inputs** tab in the top left to manage inputs, or select **Add input** in the center of the screen to add a node input. <br><br>
   ![The empty subgraph editor shows the Inputs tab and Add input button highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-inputs-add-input.png) <br><br>
2. To add a node input, select **+** next to **Nodes**. To add a parameter input, select **+** next to **Parameters**. <br><br>
   ![The subgraph inputs panel shows the Nodes and Parameters sections highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-dataset-parameter-inputs.png) <br><br>

#### Node inputs

1. Select an input type of **Files** or **Table** from the dropdown menu. <br><br>
   ![The subgraph input type dropdown menu is expanded with Files and Table options, and the input type selector is highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-input-type-dropdown.png) <br><br>
2. To add a schema, either copy required columns from an existing dataset using the **From dataset** button or manually add columns using the **Add column** button. <br><br>
   ![The subgraph input schema panel shows the From dataset and Add column buttons highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-input-schema-options.png) <br><br>

#### Parameter inputs

Parameter inputs are defined in the reusable subgraph and let each instance supply its own configuration values. Reference a parameter in a compatible transform field inside the subgraph, then configure its value when adding or editing an instance.

To configure a parameter input, select a parameter type from the first dropdown menu. Additional fields vary by the selected parameter type but can include **Element type** and **Type**.

![The highlighted parameter input configuration shows List selected with Column as the element type and String as the data type.](/docs/resources/foundry/pipeline-builder/subgraph-parameter-input-list-columns.png)

### Build the subgraph logic

With inputs defined, you can build the subgraph logic like you would in the main graph view:

1. From the input node, add transforms, splits, joins, and other logic.
2. Create an output node at the end of your transform path using **New output**.
3. Check that all expected outputs are listed in the **Outputs** tab in the subgraph editor.

![The subgraph editor shows the input node menu expanded with options to add transforms, splits, joins, unions, LLM transforms, and outputs.](/docs/resources/foundry/pipeline-builder/subgraph-build-logic-node-menu.png)

When you are done, enter a clear name in the subgraph name field in the top left, then select **Apply all** in the top right. Select **Close** to exit the subgraph editor. Your subgraph is now available in the **Reusables** menu.

![The Demo Subgraph editor shows the Apply all button highlighted in the top right.](/docs/resources/foundry/pipeline-builder/subgraph-apply-all-changes-button.png)

## Create a subgraph from existing nodes

You might already have a sequence of nodes that you want to reuse. You can package those nodes into a new subgraph.

### Select the nodes to package

1. In your main pipeline, select the nodes you want to package. For example, you might select a join, sort, and aggregation sequence.
2. Right-click the selection and select **Subgraphs**.
3. To package the nodes into a new subgraph, select **Create subgraph**. <br><br>
   ![The selected pipeline nodes have a context menu open with the Subgraphs menu expanded and Create subgraph highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-create-from-selected-nodes.png) <br><br>
4. A new subgraph editor opens containing the selected nodes, with input schemas already populated. <br><br>
   ![The subgraph editor shows the selected transforms connected to three automatically created node inputs and three output nodes.](/docs/resources/foundry/pipeline-builder/subgraph-generated-inputs-outputs.png) <br><br>
5. When the subgraph is valid and no schema errors appear, select **Apply all**, then select **Close** to exit the subgraph editor. <br><br>
   ![The Demo Subgraph editor shows the Apply all button highlighted in the top right.](/docs/resources/foundry/pipeline-builder/subgraph-apply-all-changes-button.png) <br><br>
6. Next, map your inputs in the main Pipeline Builder graph view. <br><br>
   ![The highlighted node input mapping section lists Classes, Grades, and Students, with node selection active for Classes.](/docs/resources/foundry/pipeline-builder/subgraph-map-dataset-inputs.png) <br><br>
7. After you map your inputs, select **Start** in the top right of the mapping view. Then select **Apply** in the configuration view. If the subgraph has no parameter inputs, the configuration view shows `No parameters to configure`. <br><br>
   ![The subgraph instance shows Classes, Grades, and Students mapped to node inputs with the Apply button highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-mapped-inputs-apply-button.png) <br><br>

:::callout{theme="warning"}
If any required inputs are missing, schema errors appear in the **Errors** tab and on the pipeline graph.
:::

![The Classes input has no node mapped, and the output preview shows the highlighted Missing 1 input message.](/docs/resources/foundry/pipeline-builder/subgraph-missing-input-error.png)

## Add a subgraph to your pipeline

You can add an existing subgraph to your pipeline or use it to replace selected transforms.

### Apply a subgraph to selected nodes

1. Select the source node or nodes for your subgraph.
2. In the toolbar, select the **Apply subgraph to table** icon.
3. Choose the subgraph you want to add to your pipeline.

![The Apply subgraph to table icon is highlighted in the Pipeline Builder toolbar, and the subgraph selection menu is open.](/docs/resources/foundry/pipeline-builder/subgraph-toolbar-apply-selector.png)

### Replace selected transforms with a subgraph

For **Replace with subgraph** to be enabled, every selected node must be a transform.

1. Select the transforms you want to replace, then right-click the selection and select **Subgraphs** > **Replace with subgraph**.
2. Choose an existing subgraph, map its node inputs to nodes in the pipeline, and select **Start**.
3. In the configuration view, configure any parameter inputs, then select **Apply** to replace the selected transforms.

![The selected transform nodes have a context menu open with the Subgraphs menu expanded and Replace with subgraph highlighted.](/docs/resources/foundry/pipeline-builder/subgraph-replace-selected-transforms.png)
