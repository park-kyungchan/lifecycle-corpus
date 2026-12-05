---
title: "Documentation | Integrate with Workshop > Show documents linked to objects"
source_url: "https://www.palantir.com/docs/foundry/notepad/workshop-objects/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Show documents linked to objects

Whenever objects are embedded in a document (e.g., as an [object card](/docs/foundry/notepad/widgets-object-card/) or [object property](/docs/foundry/notepad/widgets-object-property/)), Notepad keeps track of these links. This allows you to display all documents that have a link to a specific object.

## Notepad: Linked documents widget

Use the **Notepad: Linked documents** widget in Workshop to display all documents that include a link to a selected object.

![workshop\_notepad\_references\_example](/docs/resources/foundry/notepad/workshop_notepad_references_example.png)

You can adjust the widget content display style, which fields are shown, and the display order. You can also define default sorting options for the document, such as sort by author. See examples below.

![workshop\_notepad\_references\_display\_modes](/docs/resources/foundry/notepad/workshop_notepad_references_display_modes.png)

The **Notepad: Linked documents** widget automatically exposes the **Active Notepad** variable. This variable references the resource identifier (`rid`) of the currently selected document and automatically updates when the selection changes. For example, you can use it to configure the [Notepad: Embedded document](/docs/foundry/notepad/workshop-embed/) widget to display the currently selected document directly in Workshop.
