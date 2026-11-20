---
title: "Getting started"
source_url: "https://www.palantir.com/docs/foundry/agent-builder/getting-started/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-20"
note: "Publisher text of the page body only; site navigation, sidebar, footer, previous/next links and the contents list removed; nothing rewritten. Fetched with Scrapling extract get --ai-targeted."
---

# Getting started

Getting started
===============

Create an agent in Agent Builder, test it in **Preview**, and publish it.

Create an agent
---------------

1. Open **Agent Builder** at `/workspace/agent-builder/` in your Foundry enrollment.
2. Select **New agent**, enter a name, and choose a folder.
3. Select **Save** to create the agent and open the editor.

Configure the agent
-------------------

Select a language model, then write a **System prompt** describing what the agent should do. To give the agent a task when a session starts, add an **Initial user message**.

![Model selector showing available language models and details about the selected model.](/docs/resources/foundry/agent-builder/model-selector.png?width=1000)![System prompt editor showing the tabs for the system prompt and initial user message, with guidance for inserting inputs and variables.](/docs/resources/foundry/agent-builder/system-prompt-editor.png?width=700)

Add inputs, pre-computed variables, and tools as needed for your task.

### Inputs

Select **Add input** to provide data when an agent session starts. Enter `/` in a prompt to insert an input or variable value and make it available to the agent.

![Input settings in a new agent showing the name, string type, and required or optional choice.](/docs/resources/foundry/agent-builder/new-agent-input-settings.png?width=600)![System prompt editor with the slash menu open, showing the configured airport code and partner flight inputs available to insert.](/docs/resources/foundry/agent-builder/prompt-input-reference-menu.png?width=700)

### Pre-computed variables

Select **Add variable** to calculate a value before the agent runs. Within a chain, each operation after the first uses the previous operation's result. In the example below, one chain filters flights. You select those flights as the input to a second chain, which finds related booking legs and then bookings. The chain marked **Output** determines the variable's value.

![Pre-computed variable editor showing the operation picker and templates for defining an object set, computing from a function, or applying actions.](/docs/resources/foundry/agent-builder/add-variable-templates.png?width=1000)![Variable editor with two chains. One filters flights, and the other searches from those flights through booking legs to produce bookings.](/docs/resources/foundry/agent-builder/variable-operation-chains.png?width=900)

### Tools

Select **Add tool** to let the agent call a function, apply an action, query Ontology data, or use a custom tool.

![Add tool menu with Apply actions, Call function, Ontology SQL, and Custom tool options.](/docs/resources/foundry/agent-builder/add-tool-options.png?width=550)

### Session completion

Under **Session completion**, choose **Stays open** for a conversational agent. To have the agent return a structured result and end the session, choose **Ends after first valid output**, configure the **Agent output** type, and provide an initial user message.

![Session completion menu showing Stays open and Ends after first valid output.](/docs/resources/foundry/agent-builder/session-completion-options.png?width=302)

[Core concepts](/docs/foundry/agent-builder/core-concepts/#session-completion) explains how each setting affects the session.

Test in preview
---------------

1. Open the **Preview** panel on the right side of the editor.
2. Provide values for any configured inputs, then select **Start session**.

   ![Preview panel with a sample airport code entered and the partner flights option turned off before starting a session.](/docs/resources/foundry/agent-builder/flight-agent-sample-inputs.png?width=280)
3. Review the agent's response in **Preview** and inspect the run in **Debug**. If you change the configuration, start a new session to test the changes.

   ![Debug tab showing pre-run variables, agent messages, and an Ontology SQL tool call for the sample session.](/docs/resources/foundry/agent-builder/flight-agent-debug.png?width=280)

**Preview** never applies real Ontology edits, including edits from tools and actions in pre-computed variables. Actions still run during **Preview**, but their Ontology edits are not applied. These edits take effect when the published agent runs outside **Preview**.

Publish the agent
-----------------

1. Select **Save** in the editor to save any configuration changes.
2. Select **Publish** to open the **Publish as an agent** dialog.
3. Under **Agent configuration**, enter a **File name** and choose a **Location** for the published agent. Use **Browse** to select a different folder if needed.
4. Select **Publish** in the dialog. The published agent is saved as a Compass resource in the selected folder and can be used in applications such as Workshop and Automate.

After publishing, open [Agent Manager](/docs/foundry/aip/agent-stack/#observe-and-interact-with-agents) to start sessions, provide inputs, and inspect the agent's context items, event history, and state updates.
