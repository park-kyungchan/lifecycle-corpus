---
title: "Documentation | Example media workflows > Upload media"
source_url: "https://www.palantir.com/docs/foundry/media-sets-advanced-formats/upload-media/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Upload media

This guide explains how to create a workflow for uploading media. The recommended approach is to set up an action to upload media and call this action in Workshop using a Button group widget. See [upload media](/docs/foundry/action-types/upload-media/) for more information.

## Prerequisites

Before you begin, ensure you have:

* An object type with a [media reference property](/docs/foundry/media-sets-advanced-formats/media-in-ontology/).
* Permissions to create action types in your ontology. See [ontology permissions](/docs/foundry/object-permissioning/ontology-permissions/) for more information.

## Part 1: Create an action type with a media reference parameter

First, you will create an action that allows users to upload media to your object type.

1. Navigate to your object type with a media reference property in Ontology Manager. Select **New** from the action types section. <br><br>
   ![Create an action type.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-create-action-type.png) <br><br>

2. Step through the dialog to configure rules and parameters on the action type. <br><br>
   ![Configure action type rules.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-configure-action-type.png) <br><br>
   ![Action type parameter mapping.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-media-reference-parameter.png) <br><br>

## Part 2: Configure the media reference parameter

Navigate to the **Media Reference** parameter section in your action form. The supported render options are **File picker** and **Text input**.

1. Under **Display**, select **File picker** to enable drag-and-drop uploads. <br><br>
   ![Configure display options.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-file-picker.png) <br><br>

   You can also choose to make the media reference parameter optional or required using the toggle. <br><br>
   ![Configure the media reference parameter.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-media-reference-parameter-render-option.png) <br><br>

2. Choose the **Form** layout to perform single uploads. To upload multiple media files at once, you can use the **Table** layout option. <br><br>
   ![Action table layout for bulk uploads.](/docs/resources/foundry/media-sets-advanced-formats/upload-media-table-layout.png) <br><br>

## Part 3: Add the action to Workshop

Once your action type is saved, you can add it to a Workshop application inline, or by using the **Button group** widget.

1. In your Workshop application, add a [Button group widget](/docs/foundry/workshop-widgets/button-group/). <br><br>
   ![Button group widget](/docs/resources/foundry/media-sets-advanced-formats/upload-media-button-group-widget.png) <br><br>

2. Select **Action** under **ON CLICK**, and choose the action you created. <br><br>
   ![Configure action type in the Button group widget](/docs/resources/foundry/media-sets-advanced-formats/upload-media-choose-action-type.png) <br><br>

3. Select the button in your Workshop, and drag and drop files into your action form or table.

For more information about using media in Workshop applications, see [Using media in Workshop](/docs/foundry/media-sets-advanced-formats/media-in-workshop/).
