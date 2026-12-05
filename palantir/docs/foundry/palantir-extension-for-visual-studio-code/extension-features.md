---
title: "Documentation | Palantir extension for Visual Studio Code > Feature list"
source_url: "https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/extension-features/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Feature list: Palantir extension for Visual Studio Code

This page describes the features available in the Palantir extension for Visual Studio Code.

* [Transforms preview](/docs/foundry/palantir-extension-for-visual-studio-code/transforms-preview/)
  * [Active preview](/docs/foundry/palantir-extension-for-visual-studio-code/active-preview/)
  * [Code-defined input filters](/docs/foundry/palantir-extension-for-visual-studio-code/code-defined-filtering/)
* [Debug transforms](/docs/foundry/palantir-extension-for-visual-studio-code/debug-transforms/)
* [Build transforms](/docs/foundry/palantir-extension-for-visual-studio-code/transforms-build/)
* [Transforms type hints](/docs/foundry/palantir-extension-for-visual-studio-code/transforms-type-hints/)
* [Python libraries](/docs/foundry/palantir-extension-for-visual-studio-code/python-libraries/)
  * [Debug Python environment](/docs/foundry/palantir-extension-for-visual-studio-code/environment-debugger/)

## Commands

The following sections list the commands available in the Palantir extension for Visual Studio Code. Use these commands to enhance your workflow when working with Python transforms within the Palantir ecosystem, such as during pipeline development.

If a command is not integrated within the interface, you can invoke it using the **Command Palette**. You can access the Command Palette with the `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux) keyboard shortcut.

### Preview and build

#### Run preview

Executes a preview of the current transform file.

* Command: `palantir.transforms.previewFile`
* Icon: <img alt="The Run preview icon, which is a fast-forward symbol." src="./media/fast-forward.svg" width="30">

#### Build on Foundry

Initiates a build process for the selected file on Foundry.

* Command: `palantir.transforms.buildFile`
* Icon: <img alt="The Build on Foundry icon, which is a hammer symbol." src="./media/build.svg" width="30">

#### Open preview panel

Displays the preview panel for quick access to transform previews.

* Command: `palantir.transforms.openPreviewPanel`

### Transform management

#### Create new transform

Initializes a new transform project.

* Command: `palantir.transforms.createTransform`

#### Install Python environment

Sets up the Python environment necessary for developing transforms.

* Command: `palantir.transforms.initializePythonEnvironment`

#### Install Python test environment

Sets up the Python test environment for transform development.

* Command: `palantir.transforms.initializePythonTestEnvironment`

### Repository and file management

#### Open file in browser

Opens the currently selected file in a web browser.

* Command: `palantir.openFileInBrowser`

#### Open repository

Provides a quick way to access the repository in a web browser.

* Command: `palantir.openRepository`

### Accessibility

#### High contrast display

Provides a quick way to toggle between high contrast and normal themes in VS Code.

* Command: `palantir.toggleHighContrastTheme`
* Keyboard shortcut (macOS/Windows): `ctrl + option + h` / `ctrl + alt + h`

### Commands for local development only

#### Clone code repository

Allows cloning of repositories for local development.

* Command: `palantir.cloneRepository`

#### Restart Code Assist workspace

Restarts the workspace for Code Assist.

* Command: `palantir.code-assist.restartWorkspace`

#### Refresh token

Refreshes the authentication token to maintain access to Palantir services.

* Command: `palantir.refreshToken`
* Icon: <img alt="The refresh icon, which is a circle with an arrow at one end." src="./media/refresh.svg" width="30">

## Snippets

[Snippets in Visual Studio Code ↗](https://code.visualstudio.com/docs/editor/userdefinedsnippets) are templates that make it easier to enter repeating code patterns.

Below is a list of all available snippets in the Palantir extension for Visual Studio Code. The symbol **→** represents the `Tab` key.

### Long-form snippets

| Snippet                   | Output code template |
| ----------------------   | ------- |
| `python_transform→`       | A Python transform |
| `polars_transform→`       | A Python single-node transform using Polars |
| `pandas_transform→`       | A Python single-node transform using pandas |

### Short-form snippets

| Snippet                   | Output code template |
| ----------------------   | ------- |
| `ptf→`                    | A Python transform |
| `pltf→`                   | A Python single-node transform using Polars |
| `pdtf→`                   | A Python single-node transform using pandas |
