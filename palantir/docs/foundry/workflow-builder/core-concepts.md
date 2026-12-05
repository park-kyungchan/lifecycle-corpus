---
title: "Documentation | Workflow Builder > Core concepts"
source_url: "https://www.palantir.com/docs/foundry/workflow-builder/core-concepts/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Core concepts

## Interface

Workflow Builder is organized into three areas: the **graph**, **side panel**, and **bottom panel**.

![The Workflow Builder interface.](/docs/resources/foundry/workflow-builder/workflow-builder-interface.png)

1. **Graph:** The graph is the central canvas where you build your workflow. Each logical component is a [node](#node-types), and the connections between nodes define the order in which they run and how objects flow from one to the next. You can have multiple workflows within one Workflow Builder graph.

2. **Side panel:** The side panel provides the following features:
   * **Workflow overview:** A high-level summary of the workflow, including its nodes and general logical paths.
   * **Reusable parameters:** Saved parameter values you can reference across the workflow so you do not have to re-enter them each time.
   * **Preview:** Run the workflow against sample inputs to verify behavior before deploying. See [Previews](#previews).
   * **Workflow execution:** Trigger and monitor the live execution of workflows.
   * **Run history:** A record of past executions, including their inputs, outputs, and status. You can also send any previous run into a preview using the **Send to preview** button. <br><br>
     ![The Send to preview button in the Run history tab.](/docs/resources/foundry/workflow-builder/workflow-builder-send-to-preview.png) <br><br>
   * **Version history:** A log of changes to the workflow over time where you can review or revert to earlier versions.

3. **Bottom panel:** The bottom panel includes the following features:
   * **Workflow objects:** View a table of the objects in your workflows. You can filter the objects and choose which property types to display. <br><br>
     ![Filtering objects in the Workflow Objects tab.](/docs/resources/foundry/workflow-builder/workflow-builder-filter-objects.png) <br><br>
   * **Object watchlists:** Track objects as they move through a customizable watchlist to test, debug, and monitor your workflows in production.

## Node types

Build workflows in Workflow Builder by placing nodes on the graph and connecting them in sequence. The node types are **trigger**, **compute**, **use LLM**, **fork**, **effect**, **loop**, and **subgraph**. Add nodes to the graph by selecting the icons at the top of the bottom panel. You can also select a node currently on the graph and choose from the list in the menu.

### Trigger

A **trigger** node is what starts the workflow. You can customize a trigger to activate either on a specific time schedule or when an Ontology object changes.

![A trigger node in a Workflow Builder graph.](/docs/resources/foundry/workflow-builder/workflow-builder-trigger.png)

### Compute

Use a **compute** node to either run an existing function or build a new transform without needing to input code.

To run an existing function, select **Run a function** from the dropdown menu in the top right corner of the panel.

![A compute node running a function.](/docs/resources/foundry/workflow-builder/workflow-builder-compute-function.png)

To build a new transform without code input, select **Build a transform** from the dropdown menu instead.

![A compute node building a transform.](/docs/resources/foundry/workflow-builder/workflow-builder-compute.png)

### Use LLM

The **use LLM** node offers a convenient way to execute large language models (LLMs) in your workflows.

![A use LLM node in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-use-llm.png)

You can also call Ontology tools for the model to use when completing a task. Tools are external functionalities or APIs that can be used by a large language model (LLM) to perform specific actions or retrieve information, such as actions, object queries, or functions.

Select the tool icon on the right to get started.

![The Add tool option for the use LLM node.](/docs/resources/foundry/workflow-builder/workflow-builder-use-llm-tools.png)

### Fork

Use the **fork** node to branch the workflow into multiple paths based on a condition, so different cases follow different logic. Each fork node has an associated **after fork** node, which lets you specify logic to run after all forked cases are complete. The after fork node is always tied to its fork node and cannot be edited or moved on its own.

![A fork node in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-fork.png)

Forks can be nested inside other forks and loops.

### Effect

Use the effect node to call an action or do nothing. Actions can include editing an Ontology object or sending a notification.

![An effect node in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-effect-node.png)

Use the **Do nothing** option for branches in a fork node that do not require any action. This makes it easy to see which route was taken when previewing your workflow.

### Subgraph

A subgraph lets you group a set of nodes into a reusable unit. This makes it possible to build complex workflows by combining regular nodes with subgraph nodes. To create a subgraph, choose the **Subgraph** option at the top of the page.

Building a subgraph works the same way as building any other workflow that starts with a trigger. However, instead of a standard **Trigger** node, you start with a **Subgraph** node.

![Configuring a subgraph node in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-create-subgraph.png)

To use an existing subgraph, select the **Call subgraph** node option when adding a node to your graph.

![The option to call a subgraph when selecting a node in the graph.](/docs/resources/foundry/workflow-builder/workflow-builder-call-subgraph.png)

Subgraphs currently cannot be reused across different Workflow Builder graphs. However, you can copy and paste a subgraph directly, or copy and paste a workflow that uses a subgraph. When pasting a workflow, the subgraph is automatically added to your new Workflow Builder graph.

### Loop

Use a **loop** node to iterate over a list of elements, such as an object set. For each loop node you must define the following:

* **Element variable name:** Represents a single item in the list, used within the loop.
* **Index variable name:** The index of the current item. The index starts at 0.

Every loop node has an associated **after loop** node, which lets you specify logic to run after all iterations are complete. The after loop node is always tied to its loop node and cannot be edited or moved on its own.

![Loop node example in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-loop-node.png)

Loops can be nested inside other loops and forks.

## Previews

After building a workflow, you can test it end to end before publishing. Conduct previews from the side panel, without leaving the graph.

![Example of a Workflow Builder preview.](/docs/resources/foundry/workflow-builder/workflow-builder-error-run.png)

### Start preview

Select **+ Add** on the workflow you want to preview, then choose the inputs to run against. You can select multiple real objects and run them through the workflow at the same time, and you can run as many tests in parallel as you want.

![Running multiple previews in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-preview-panel.png)

### Watch the preview path

A preview run lets you watch each object move through the graph and view the exact path it takes, including which branch it follows at a fork.

Previews are live; once started, a run automatically re-executes as you edit the graph, so you can view the effect of each change immediately.

### Stop preview mode

To leave preview mode, select the **pause** icon at the top of the graph or in the side panel, or **Stop all** at the top of the side panel.

![The pause and stop buttons for previews in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-preview-stop.png)

### View selected node values

You can inspect what happens at each node. To view a node's value, hover over the node in the side panel.

![Example of a node value within a preview.](/docs/resources/foundry/workflow-builder/workflow-builder-intermediate-value.png)

Because previews operate on real objects, you can confirm a workflow behaves as expected against actual data before you publish it.

### View preview outputs and edits

When a preview completes, the execution path automatically collapses to reveal the **Outputs** section, which lists every object that was created, edited, or deleted. Expand any row to view the object's exact values.

![Example of preview outputs in Workflow Builder.](/docs/resources/foundry/workflow-builder/workflow-builder-test-run-outputs.png)
