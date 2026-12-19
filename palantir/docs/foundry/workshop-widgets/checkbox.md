---
title: "Documentation | Filtering and selection > Checkbox"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/checkbox/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Checkbox

The **Checkbox** widget lets users toggle a boolean variable. The variable is `true` when the checkbox is selected and `false` when it is cleared.

## Configuration options

Configure the text and output variable for the checkbox:

* **Label:** Enter the text to display above the checkbox.
* **Checkbox label:** Enter the text to display beside the checkbox.
* **Checked value:** Select the boolean variable that stores the checkbox state. Configure the variable's default value to set the initial state.

You can reuse the boolean variable in other widget configurations, such as a section's visibility condition. Learn more about [Workshop variables](/docs/foundry/workshop/concepts-variables/).

## Save the checkbox state

Enable [state saving](/docs/foundry/workshop/state-saving/) for the output variable to let users save and restore their checkbox selection.
