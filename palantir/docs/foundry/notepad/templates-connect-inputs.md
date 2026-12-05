---
title: "Documentation | Templates > Connect inputs to widget"
source_url: "https://www.palantir.com/docs/foundry/notepad/templates-connect-inputs/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Connect inputs to widget

After [adding template inputs](/docs/foundry/notepad/templates-inputs/) to your document, you need to connect the inputs to your templatizable widgets. Review the reference for each individual widget to learn more about which properties can be templatized for each widget in a document template.

Start by selecting the widget you want to connect to a template input and open the widget properties panel on the right. Then click on **Select** and select an existing template input or create a new one. This will connect the input with the widget.

In the example shown below, an [object property](/docs/foundry/notepad/widgets-object-property/) widget gets connected to the already existing `aircraft_parameter` input. After connecting it, the object property value is driven by the configured preview value for the `aircraft_parameter`.

![notepad\_template\_connect\_inputs](/docs/resources/foundry/notepad/notepad_template_connect_inputs.png)
