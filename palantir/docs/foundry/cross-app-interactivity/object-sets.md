---
title: "Documentation | Media types reference > Object sets"
source_url: "https://www.palantir.com/docs/foundry/cross-app-interactivity/object-sets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Object sets

An object set represents an unordered collection of objects of a single media type. See [media types](/docs/foundry/cross-app-interactivity/drag-and-drop-overview/#media-types) and [Palantir media types](/docs/foundry/cross-app-interactivity/drag-and-drop-overview/#palantir-media-types) for more information.

## Foundry

These are media types primarily used for transporting data in Foundry and are backed by Foundry concepts.

### Foundry object set

**Media type:** `"application/x-vnd.palantir.rid.object-set.temporary-object-set"`

**Data shape:** `string[]`

This media type can be used for transporting Foundry object set RIDs on a DataTransfer. See [object sets (TSv1)](/docs/foundry/functions/api-object-sets/#api-object-sets) for more information.

Refer to the [drag and drop zone tutorial](/docs/foundry/cross-app-interactivity/tutorial/) for guidance on how to use this media type to implement drag and drop for your application.

#### Usage

This media type can be written to a DataTransfer as follows:

```typescript
const objectSetRids = ["ri.object-set.main.temporary-object-set.XXXXXXXX", "ri.object-set.main.temporary-object-set.YYYYYYYYY"]
event.dataTransfer.setData(
    "application/x-vnd.palantir.rid.object-set.temporary-object-set",
    JSON.stringify(objectSetRids)
);
```

#### Examples

If your Workshop section title is made draggable, it becomes a drag zone that adds the object set media type to the drag payload.

<img src="./media/drag.png" width=600 alt="Foundry Draggable Workshop Section Title">

This drag payload can then be dropped onto a Vertex graph.

<img src="./media/vertex-graph.png" width=600 alt="Foundry Vertex Graph">
