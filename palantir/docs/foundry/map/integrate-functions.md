---
title: "Documentation | Integrate data for the map > Use functions to customize maps"
source_url: "https://www.palantir.com/docs/foundry/map/integrate-functions/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Use functions to customize maps

Use [functions](/docs/foundry/functions/overview/) in the Map application to create custom shapes, symbols, and labels from your object data, and to generate dynamic values for objects.

## Choose between rendering functions, styling functions, and pipelines

You can customize a map by generating content with a [rendering function](/docs/foundry/map/rendering-functions/), calculating styling values with a [styling function](/docs/foundry/map/function-based-styling/), or preparing data in a [pipeline](/docs/foundry/pipeline-builder/core-concepts/). Choose the approach based on what you need to calculate and where you need to use the result.

| Approach | Best suited for | Example |
| --- | --- | --- |
| Rendering functions | Creating shapes and defining their appearance when the map displays your data. | Calculate a flight path from origin and destination locations, then color it by delay. |
| Function-based styling | Calculating values used to style an existing display. | Calculate a delay category and map each category to a color in the style panel. |
| Pipelines | Calculating and storing results for reuse across maps and other workflows. | Calculate route geometry or coverage areas and expose them as object properties. |

### Rendering functions

Use [rendering functions](/docs/foundry/map/rendering-functions/) to give you control over both the geometry and its appearance:

* **Create a geometry without storing it on the object.** For example, a flight object may contain only origin and destination locations. A rendering function can calculate a path or surrounding area when the map displays the object, without adding a property to store that geometry.
* **Combine geometry and styling logic.** Use calculations across multiple properties to determine the shapes, labels, and styles to display. For example, calculate a flight path and color it according to the difference between its actual and scheduled arrival times. Styling functions can perform complex calculations while rendering functions control the geometries those calculations produce.
* **Combine multiple visualizations.** Add rendering functions alongside existing displays. For example, show an object's location, a coverage area, and a direction indicator together, with each function contributing a separate visualization.

Rendering functions are useful when the output is primarily for visualization or depends on inputs you want to configure separately for each map.

### Function-based styling

Use [function-based styling](/docs/foundry/map/function-based-styling/) when the existing display already provides the geometry you need.

Your function calculates a value for each object, and the map's styling controls determine how to present that value. This lets you keep color mappings and gradients configurable in the style panel without defining geometry in code. Calculated values can also appear in the **Selection** panel.

### Pipelines

Use a [pipeline](/docs/foundry/pipeline-builder/core-concepts/) when the calculated geometry or value should become reusable data. Once exposed as object properties, the results can support maps, filters, analysis, and other applications.

Pipelines are useful for expensive calculations that many users or workflows need to reuse. They also let you manage the calculation as part of your data preparation workflow.

The results update as the pipeline processes new data and those changes become available in the Ontology. Changing a map's function inputs does not recalculate a stored pipeline result.

You can combine these approaches. For example, calculate a complex coverage boundary in a pipeline, then use a styling function to color it or a rendering function to add contextual shapes and labels.

## Performance considerations

Each approach runs its calculation at a different time and reuses results in a different way:

* **Object rendering functions** run when the map displays an object. The platform caches each result by function version and inputs, then reuses it across users instead of repeating the calculation. Object set rendering functions do not use this cache.
* **Styling functions** run when the map displays a layer. The Map application sends objects to the function in batches and reuses results within the current map.
* **Pipelines** run as part of your data preparation, before users open the map. The map loads stored results instead of calculating them, in exchange for pipeline processing and storage.

For all three approaches, performance also depends on the number of objects, the complexity of the calculation, and the amount of geometry displayed.

## Next steps

* **Rendering functions:** [Create a rendering function](/docs/foundry/map/rendering-functions/#create-a-rendering-function), then [add it to a map](/docs/foundry/map/application-styles/#add-a-rendering-function).
* **Function-based styling:** [Define a function for styling](/docs/foundry/map/function-based-styling/#define-a-function-for-styling), then select it as a value source in [value-based styling](/docs/foundry/map/visualize-objects/#value-based-styling).
* **Pipelines:** [Learn about Pipeline Builder](/docs/foundry/pipeline-builder/overview/) to calculate and store results as object properties.
