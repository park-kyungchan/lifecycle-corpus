---
title: "Documentation | Variable types and usage > Variable folders"
source_url: "https://www.palantir.com/docs/foundry/workshop/variable-folders/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Variable folders

Use variable folders to group related [variables](/docs/foundry/workshop/concepts-variables/) in a Workshop module. You can create folders from the **Variables** panel or from a variable's configuration.

## Create a folder from the Variables panel

1. Open your module in Edit mode and select **Variables**.
2. Select **Add folder**, the folder icon with a plus sign in the panel header.

![The folder icon in the Variables panel header.](/docs/resources/foundry/workshop/variables-variable-folders-create-folder-from-panel.png)

The new folder appears in the panel with a generated name, such as `folder`.

![A newly created folder in the Variables panel.](/docs/resources/foundry/workshop/variables-variable-folders-created-folder-in-panel.png)

Double-select the folder name to rename it, then press `Enter` to confirm. Choose a name that describes the variables it contains, such as `Filters` or `Display settings`.

## Create a folder from a variable

1. Open a variable's configuration.
2. Select the folder selector in the configuration header. For a variable without a folder, this appears as a folder icon beside the variable type.
3. Enter a new folder name in the search field.
4. Select the entry marked **Create**. Workshop creates the folder and assigns the variable to it.

## Assign variables to folders

Open a variable's configuration, select the folder selector in the header, and choose an existing folder. The selected folder name appears in the header.

![A variable assigned to a folder.](/docs/resources/foundry/workshop/variables-variable-folders-variable-in-folder.png)

You can also drag variables into a folder in the **Variables** panel. To remove a variable from its folder, select the remove icon on the folder name in the variable's configuration header. This removes the folder assignment and keeps the variable.

## Expand and collapse folders

Select the arrow beside a folder name to expand or collapse its contents. Collapsing a folder changes the panel display without changing how its variables work.

![An expanded folder showing its variables.](/docs/resources/foundry/workshop/variables-variable-folders-open-folder-in-panel.png)

![A collapsed folder in the Variables panel.](/docs/resources/foundry/workshop/variables-variable-folders-collapsed-folder-in-panel.png)

## Delete a folder

Move or remove all variables from a folder before selecting its delete icon. Workshop disables folder deletion while the folder contains variables.
