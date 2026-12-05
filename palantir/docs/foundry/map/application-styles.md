---
title: "Documentation | Visualize Ontology data > Default styles"
source_url: "https://www.palantir.com/docs/foundry/map/application-styles/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Default styles

The Map application can use the application styles configured for an object type in Ontology Manager. Application styles enable you to reuse object styles across maps without configuring each display separately. Default displays and rendering functions can show geometry, Web Mercator raster imagery, events, and moving objects. Review the [possible function outputs documentation](/docs/foundry/map/rendering-functions/#possible-function-outputs) to learn more about how you can use rendering functions to produce additional styles.

:::callout{theme="warning" title="Default styles require Map Rendering Service"}
Default styles and rendering functions are only available if your enrollment contains Map Rendering Service (MRS) and these displays are enabled in the Map application. If your enrollment contains MRS, the **Application styles** tab is available for object types in [Ontology Manager](/docs/foundry/ontology-manager/overview/). <br><br> Contact Palantir Support with questions about MRS availability or installation.
:::

To use default displays, your object type must have [application styles configured](#configure-application-styles). To add a rendering function, you must have access to a published function that supports your layer's object type.

![Raster tiles cover the map with a weather pattern, while smaller tiles show satellite imagery in a specific area.](/docs/resources/foundry/map/mrs-raster-tiles.png)

## Configure application styles

Application styles define how an object type appears on a map. They can include points, symbols, lines, polygons, labels, and rendering functions. For example, a weather station object type could use different symbols and colors for different weather conditions.

To configure an object type's application styles, open the object type in Ontology Manager and select **Application styles**. Configure its geometry styles and any rendering functions, then save your changes. You need permission to edit the object type to configure its application styles.

![The Application styles panel in Ontology Manager showing the default geometry styles and rendering functions for a US State object type.](/docs/resources/foundry/map/application-styles.png)

:::callout{theme="neutral"}
An object layer keeps the application styles it loaded when it was created. Later changes in Ontology Manager do not automatically update that layer. Removing and adding a default display again uses the layer's existing application styles.
:::

## Use default displays

When you [add objects to a map](/docs/foundry/map/add-to-map/), the new object layer automatically includes the default displays enabled in the object type's application styles.

To view the default displays on your map:

1. Select the object layer in the **Layers** panel.
2. Open the **Style** tab.
3. Expand a display to inspect its configuration.

![An object layer's Style tab showing default displays alongside the resulting points, lines, and labels on a 2D map.](/docs/resources/foundry/map/geometry-mrs-in-maps.png)

You can also select **Edit style** from a default geometry display to open the object type's application styles in Ontology Manager. Changes you make there do not update existing layers.

### Remove or restore a default display

You can remove a default display from a layer without changing the object type's application styles. To restore it, select **Add display**, then choose the display under **Display presets**.

To change how a default display looks, add other [display types](/docs/foundry/map/visualize-objects/#displays) or [add a separate rendering function](#add-a-rendering-function) instead.

## Add a rendering function

A [rendering function](/docs/foundry/map/rendering-functions/) creates map content from an object or a collection of objects. For example, a function could draw a coverage area around each weather station, with its radius determined by an object property or a value you enter.

To add a rendering function:

1. In a 2D map, select an object layer in the **Layers** panel.
2. Open the **Style** tab.
3. Select **Add display**.
4. Under **Available displays**, select **Rendering function**.
5. Expand the new display and use **Select Function** to choose a function.
6. Configure the function's inputs. Depending on the function, you can enter fixed values or select object properties. Complete any required inputs to display the result.

![A Rendering function display with a selected coverage-area function, its configurable inputs, and the resulting range fans around bus locations on the map.](/docs/resources/foundry/map/rendering-function-on-map.png)

You can add multiple rendering function displays to a layer and configure each independently. To adjust a function you added, expand its display and change its inputs. Remove the display when you no longer need its visualization. These changes apply to your map and do not change the object type's application styles.

If you cannot find a function, check that it has been published, supports your object type, and is accessible to you. A function must be designed for map rendering to appear in this selector. For more checks, review [Troubleshoot missing functions](/docs/foundry/map/rendering-functions/#troubleshoot-missing-functions).

## View events and moving objects

Default displays and rendering function displays can show content that changes with the map's [time selection](/docs/foundry/map/time-overview/#selected-time-and-time-range):

* **Events:** Show map content during a defined time interval.
* **Moving objects:** Animate positions and tracks using [geotemporal series](/docs/foundry/geospatial/geotemporal-series-overview/).

Use the map's time controls to explore the configured event intervals and track positions.

![A 2D map and its time controls showing a moving object's track and event content at the selected time.](/docs/resources/foundry/map/animated-renderables.gif)

## Troubleshoot missing displays

If a saved map cannot load display content, the Map application shows one notification, even when several layers are affected: `Failed to load map renderers. Some displays on this map may not appear.`

Until the displays load successfully, the map may be missing content.

To identify what failed to load, open a layer's **Style** tab and hover over the warning beside **Displays**. The warning indicates whether application styles or rendering functions are unavailable. If the failure only affects the displays you can add or edit, and not the displays already on the map, the warning appears without a map notification.

## Limitations

Default displays and rendering function displays have the following limitations:

* **Default display overrides:** You can remove and restore default displays, but you cannot edit their geometry styles or function inputs in the Map application.
* **3D mode:** These displays do not appear in 3D mode.
* **Function inputs:** Some input types are not supported as configurable inputs. Review [Configure function inputs](/docs/foundry/map/rendering-functions/#configure-function-inputs) for details.
* **Time series:** Tracks must use [geotemporal series](/docs/foundry/geospatial/geotemporal-series-overview/). Tracks configured with [time series properties](/docs/foundry/map/integrate-objects/#track-objects) are not supported.
* **Interfaces:** Application styles come from object type configuration. Application styles on [interfaces](/docs/foundry/interfaces/interface-overview/) are not supported.
* **Marketplace:** These displays are not supported in [Map templates distributed through Marketplace](/docs/foundry/map/marketplace-map-templates/).
