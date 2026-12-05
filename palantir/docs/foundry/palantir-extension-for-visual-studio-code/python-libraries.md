---
title: "Documentation | Palantir extension for Visual Studio Code > Python libraries"
source_url: "https://www.palantir.com/docs/foundry/palantir-extension-for-visual-studio-code/python-libraries/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Python libraries

The Palantir extension for Visual Studio Code contains a library panel that allows you to manage the Python libraries inside your Project.
You can search for libraries and install different versions.

![Visual Studio Code library panel.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/libraries-panel.png)

When you install a library, the extension automatically adds the dependency to the [meta.yaml](/docs/foundry/transforms-python/project-structure/#metayaml) file and updates the Python environment.

## Project imports

When you try to install a library from a backing repository that is not imported into your project, you will be prompted to add that backing repository and you must choose **Yes** to continue.

![Backing repository import.](/docs/resources/foundry/palantir-extension-for-visual-studio-code/import-backing-repo.png)
