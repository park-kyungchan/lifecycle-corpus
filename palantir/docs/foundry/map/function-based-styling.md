---
title: "Documentation | Visualize Ontology data > Function-based styling"
source_url: "https://www.palantir.com/docs/foundry/map/function-based-styling/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Function-based styling

Use [functions](/docs/foundry/functions/overview/) in the Map application to calculate values for objects. You can display these values in the **Selection** panel or use them to style objects through [value-based styling](/docs/foundry/map/visualize-objects/#value-based-styling).

To create shapes and define their appearance in code, use a [rendering function](/docs/foundry/map/rendering-functions/) instead. To compare the approaches, review [Use functions to customize maps](/docs/foundry/map/integrate-functions/).

## Define a function for styling

A function must meet the following conditions to be used for styling in the Map application:

* Its first argument must be an array or object set containing the objects to style. In Workshop, the function can also [accept additional arguments](#pass-additional-arguments-in-workshop).
* It must return a key-value map where each key is an object from the input and each value is a string or number.
  * In [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/), use `FunctionsMap` to return the map.
  * In [TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/), use `Record` with `ObjectSpecifier` keys to return the map.

The following function calculates the percentage of canceled flights on each route:

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Double } from "@foundry/functions-api";
import { ExampleDataRoute } from "@foundry/ontology-api";

export class DerivedPropertyFunctions {
    @Function()
    public async flightCancellationPercentage(routes: ExampleDataRoute[]): Promise<FunctionsMap<ExampleDataRoute, Double>> {
        const routeMap = new FunctionsMap<ExampleDataRoute, Double>();

        const allFlights = await Promise.all(routes.map(route => route.flights.allAsync()));

        for (let i = 0; i < routes.length; i++) {
            const route = routes[i];
            const flights = allFlights[i];
            const cancelledFlights = flights.filter(flight => flight.cancelled);
            const cancellationPercentage = (cancelledFlights.length / flights.length) * 100;
            routeMap.set(route, cancellationPercentage);
        }

        return routeMap;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSpecifier, Osdk } from "@osdk/client";
import { Double } from "@osdk/functions";
import { ExampleDataRoute } from "@ontology/sdk";

async function flightCancellationPercentage(routes: Osdk.Instance<ExampleDataRoute>[]): Promise<Record<ObjectSpecifier<ExampleDataRoute>, Double>> {
    const routeMap: Record<ObjectSpecifier<ExampleDataRoute>, Double> = {};

    await Promise.all(routes.map(async route => {
        let totalFlights = 0;
        let cancelledFlights = 0;

        for await (const flight of route.$link.flights.asyncIter()) {
            totalFlights++;
            if (flight.cancelled) {
                cancelledFlights++;
            }
        }

        routeMap[route.$objectSpecifier] = totalFlights === 0
            ? 0
            : (cancelledFlights / totalFlights) * 100;
    }));

    return routeMap;
}

export default flightCancellationPercentage;
```

The TypeScript v2 example uses [link traversal](/docs/foundry/ontology-sdk/typescript-osdk/#links) to read all linked flights, including results across multiple pages. Routes with no linked flights return zero.

:::callout{theme="warning"}
The Map application passes objects to your function in batches, not all at once, and expects a value for every object in each batch. Your function must return the same value for an object regardless of which other objects are in the batch.
:::

## Apply a function to a map

After you publish your function, you can use its values in the Map application to:

* **Style a display:** In a display attribute, such as color, select **Function** as the value source, then choose your function. Learn more about [value-based styling](/docs/foundry/map/visualize-objects/#value-based-styling).
* **Show values in the Selection panel:** On the **Properties** tab of the [**Selection** panel](/docs/foundry/map/selection/#selection-panel), select the plus icon, then choose your function.
* **Add values to labels:** Include function values in a layer's [label content](/docs/foundry/map/visualize-objects/#label-content-for-object-layers).

## Pass additional arguments in Workshop

In the [Workshop Map widget](/docs/foundry/workshop-widgets/map/), a styling function can accept other arguments in addition to the object input. The widget always provides the objects as the first argument and shows only the additional arguments in its configuration, where you can set each one to a variable.

<img src="./media/styling-functions.png" alt="Additional arguments to a styling function in the Workshop Map widget." width="350" />
