---
title: "Documentation | Templates > Add template inputs"
source_url: "https://www.palantir.com/docs/foundry/notepad/templates-inputs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Add template inputs

Document templates accept input parameters which are used to drive the widget content in new documents created from the template.

To add a parameter to a document template, open the template and select the template inputs panel in the left panel of the application. Use the **+ Add template input** option to add a string, number, date, timestamp, object, or object set input. The widget type dictates what input type can be consumed.

For each template input, you can set a **preview value**. A preview value allows you to link a template input to a specified value while configuring the template. A preview value is not a default value and has no relevance for the generation step. Preview values are only used for ensuring that input parameters and widgets are correctly set up.

Afterward, you can use the template inputs to [drive the configuration](/docs/foundry/notepad/templates-connect-inputs/) of your templatizable widgets.

Existing input parameters can be renamed and assigned a new preview value. You can also delete input parameters if they are not in use by any widget.

![Notepad template inputs left panel.](/docs/resources/foundry/notepad/notepad_template_add_inputs.png)
