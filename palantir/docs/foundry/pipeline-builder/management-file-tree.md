---
title: "Documentation | Pipeline management > Folders in Pipeline Builder"
source_url: "https://www.palantir.com/docs/foundry/pipeline-builder/management-file-tree/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Folders in Pipeline Builder

To help manage large pipelines efficiently, organize nodes into different folders and sub-folders in Pipeline Builder. Show only the nodes in a folder or set of folders to focus on pipeline subsections for an improved navigation and editing experience.

## Folder setup

1. To set up folders, select the **Pipeline file tree** folder icon on the left side of your pipeline workspace. <br><br>
   ![The Pipeline file tree side bar.](/docs/resources/foundry/pipeline-builder/file-tree-side-bar.png) <br><br>
2. At the top of the sidebar, select the folder icon with the plus sign to add a new folder. You can rename the folder in the provided text box. <br><br>
   ![The create new folder button in Pipeline Builder.](/docs/resources/foundry/pipeline-builder/file-tree-new-folder.png) <br><br>
3. To move nodes into folders, highlight them directly from the pipeline file tree sidebar or select them on the graph, which will automatically highlight the nodes in the sidebar. Select and drag the highlighted nodes into the desired folder. <br><br>
   ![Selecting two nodes and placing them into a folder.](/docs/resources/foundry/pipeline-builder/file-tree-move-items.png) <br><br>
   ![Selecting nodes from a graph, which highlights the nodes in the side panel.](/docs/resources/foundry/pipeline-builder/file-tree-graph-selection.png) <br><br>
4. Optionally, you can create sub folders by dragging an existing folder into another folder, or by selecting the three dots next to the parent folder and hovering over **Create folder**. You can then rename your new sub-folder in the provided text box.

![Sub-folder creation using "Create folder" and the provided text box.](/docs/resources/foundry/pipeline-builder/file-tree-sub-folder.png)

## Delete folders

1. Select the three dots on the right side of the specified folder.
2. Select **Delete folder**.

:::callout{theme="warning"}
Deleting folders will also delete the nodes inside those folders.
:::

![The delete option on a folder.](/docs/resources/foundry/pipeline-builder/file-tree-delete-folder.png)

## Show and hide folders

Once the folders are set up, you can easily show and hide node sections by selecting the eye icons on the specified folder.

![The show hide functionality on a folder.](/docs/resources/foundry/pipeline-builder/file-tree-show-hide.png)

To center the nodes in a folder on your graph, select the target icon.

![The target icon to center your graph around the nodes in the folder.](/docs/resources/foundry/pipeline-builder/file-tree-target.png)
