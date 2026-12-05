---
title: "Documentation | Custom widgets > Display map tiles"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/map-tiles/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Display map tiles

Custom widgets can display raster and vector map tiles from tile sources configured in Foundry. A `mapTileLayer` parameter lets application builders select a layer in Workshop or the custom widgets playground.

Foundry provides a JSON style document for the selected tile source that follows the [Mapbox Style Specification ↗](https://docs.mapbox.com/style-spec/guides/). You can render this style with [Mapbox GL JS ↗](https://docs.mapbox.com/mapbox-gl-js/guides/) or [MapLibre GL JS ↗](https://maplibre.org/maplibre-gl-js/docs/).

:::callout{theme="warning"}
Marketplace does not package tile sources used by custom widgets. If you install a [Marketplace product](/docs/foundry/custom-widgets/marketplace/) containing a Workshop module in another Foundry enrollment, the installed module retains the tile source reference from the source enrollment. Installation does not create a tile source in the destination enrollment.
:::

## Set up a tile source

You can use any tile source available in the layer selector. To add or change a source, an administrator with permission to manage tile sources can open [Control Panel](/docs/foundry/administration/control-panel/), select the relevant space, and open **Tiles**. Contact Palantir Support if **Tiles** is unavailable or you need help configuring a source.

## Set up your widget

Update your widget packages by running the following commands in your terminal:

```bash
npm install @osdk/widget.client@latest @osdk/widget.client-react@latest
npm install --save-dev @osdk/widget.vite-plugin@latest
```

Add a `mapTileLayer` parameter to your widget configuration:

```typescript tab="src/main.config.ts"
import { defineConfig } from "@osdk/widget.client";

export default defineConfig({
  id: "mapWidget",
  name: "Map",
  type: "workshop",
  parameters: {
    mapLayer: {
      displayName: "Map tiles",
      type: "mapTileLayer",
    },
  },
  events: {},
});
```

The parameter value contains the selected layer's `tileSourceId`. It is read-only and cannot be updated through widget events.

## Render the map

Use the selected `tileSourceId` to construct the style URL, and pass it to your map renderer:

```typescript
const styleUrl = `${window.location.origin}/api/v3/media/tileSources/${tileSourceId}/style?preview=true`;
```

Custom widgets enforce a strict content security policy (CSP) that blocks `blob:` worker URLs. Configure your renderer to load its worker from your widget's assets. For Mapbox GL JS, use the [strict CSP bundle and worker setup ↗](https://docs.mapbox.com/mapbox-gl-js/guides/security-and-testing/#strict-csp-environments).

### MapLibre example

Install the latest MapLibre GL JS release to use the worker setup required by the widget's CSP:

```bash
npm install maplibre-gl@latest
```

Use [MapLibre's Vite worker setup ↗](https://maplibre.org/maplibre-gl-js/docs/#installation) to configure the worker before creating a map, and include [MapLibre's CSS ↗](https://maplibre.org/maplibre-gl-js/docs/#maplibre-css). This example creates a map when a layer is selected and removes it when the selection changes or the widget unmounts.

```tsx tab="src/Widget.tsx"
import { useFoundryWidgetContext } from "@osdk/widget.client-react";
import { Map, setWorkerUrl } from "maplibre-gl";
import workerUrl from "maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url";
import "maplibre-gl/dist/maplibre-gl.css";
import { useEffect, useRef } from "react";
import type MainConfig from "./main.config.js";

setWorkerUrl(workerUrl);

const useWidgetContext = useFoundryWidgetContext.withTypes<typeof MainConfig>();

export const Widget = () => {
  const { parameters } = useWidgetContext();
  const tileSourceId = parameters.values.mapLayer?.tileSourceId;
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (containerRef.current == null || tileSourceId == null) return;

    const map = new Map({
      container: containerRef.current,
      style: `${window.location.origin}/api/v3/media/tileSources/${tileSourceId}/style?preview=true`,
      center: [0, 0],
      zoom: 1,
    });

    return () => map.remove();
  }, [tileSourceId]);

  return <div ref={containerRef} style={{ height: 400 }} />;
};
```

## Select a layer

In the custom widgets playground, select a layer for the **Map tiles** parameter.

![The custom widgets playground displays a map with a tile layer selected in the configuration panel.](/docs/resources/foundry/custom-widgets/map-tiles-playground.png)

To use the widget in Workshop, [publish your widget set](/docs/foundry/custom-widgets/publish/), [embed the widget](/docs/foundry/custom-widgets/embedding-in-workshop/), and select a layer under **Map tiles** in the **Widget setup** panel. This parameter uses a layer selector rather than a Workshop variable binding.
