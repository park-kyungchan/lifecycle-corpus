---
title: "Documentation | Palantir extension for Visual Studio Code > Debug transforms"
source_url: "https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/debug-transforms/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Debug transforms

The Palantir extension for Visual Studio Code supports inspecting variables when debugging Python transforms. Complex data structures such as DataFrames can be loaded into the extension's **Preview** panel, allowing you to verify transform accuracy and identify issues before [initializing a build](/docs/foundry/palantir-extension-for-visual-studio-code/transforms-build/).

## Start a debug session

To use debugging features with the Palantir extension for Visual Studio Code, open a Python file containing a transform. Set at least one breakpoint in your code to pause execution when that code is executed. When the breakpoint is reached, Visual Studio Code's **Debug** panel will open automatically and display the variables currently in scope.

To start a debug session, select **Debug** above the transform.

![The "Debug" option above an example Python transform.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/transform-debug-button.png)

When a breakpoint is reached in your debugging session, you can inspect supported variables using the **Preview** panel through the following two methods:

* Select **🔎 Inspect current value of …** above the variable you wish to inspect <br><br>
  ![The "Inspect variable" option above an example Python transform.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/transform-inspect-variable-button.png) <br><br>
* Right-click on the variable in Visual Studio Code's **Debug** panel and select **Palantir: Inspect variable**.

![The "Inspect variable" option in Visual Studio Code's Debug panel.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/transform-inspect-variable-context-menu.png)

Inspecting a variable will load it into the extension's **Preview** panel. You can then view the variable's contents and use the **Preview** panel's features to explore the data, such as viewing column statistics.

![A variable being inspected through the extension's Preview panel.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/transform-inspect-variable-preview.png)
