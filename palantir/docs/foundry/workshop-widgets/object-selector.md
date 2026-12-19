---
title: "Documentation | Filtering and selection > Objects selector"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/object-selector/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Objects selector

The **Objects selector** widget lets users select multiple objects from an input object set. It stores the selected objects in an object set variable that you can use in other widgets. For a single selection, use the [Object Dropdown](/docs/foundry/workshop-widgets/object-dropdown/).

## Configure the widget

To connect the available objects and the selection:

1. Set **Input object set** to the object set variable containing the objects users can select.
2. Set **Selected objects** to the object set variable that stores the selection.
3. Set **Label** to describe the selection to users.

Use the selected object set as the input to an [Object Table](/docs/foundry/workshop-widgets/object-table/) or another widget to display the selected objects.

## Customize selection behavior

You can configure the following options:

* **Custom placeholder:** Replace the default search prompt with text appropriate for your workflow.
* **Clear text on selection:** Enable this option to clear the search text after a selection.
* **For selected objects not in input data:** Choose how to handle selected objects that are not in the input object set.
* **On object selection:** Configure a [Workshop event](/docs/foundry/workshop/concepts-events/) to run after the user changes the selection and closes the picker.

Existing widgets using legacy selection behavior can also have a separate default selection variable. Review that configuration before upgrading selection behavior.
