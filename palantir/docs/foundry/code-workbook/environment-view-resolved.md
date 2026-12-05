---
title: "Documentation | Environment > View resolved environment"
source_url: "https://www.palantir.com/docs/foundry/code-workbook/environment-view-resolved/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# View resolved environment

After obtaining a Spark environment, you can view the exact packages installed in the Spark environment in the Resolved Dependencies dialog. To open the dialog, select **Environment > View resolved packages**. The dialog will show a list of the direct and transitive dependencies.

![environment view resolved](/docs/resources/foundry/code-workbook/environment-view-resolved.png)

A direct dependency is a package explicitly specified by the user to include in the Spark environment. You can specify direct dependencies in the **Customize Spark Environment** menu.

A transitive dependency is a package relied upon by a direct dependency. For example, depending on `statsmodels` transitively imports `NumPy`, `SciPy`, `MatPlotLib`, and their dependencies as well.

![environment view dependency tree](/docs/resources/foundry/code-workbook/environment-view-tree.png)
