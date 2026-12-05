---
title: "How do I store the polygon drawn on the map by a user to an object instance?"
source_url: "https://community.palantir.com/t/137"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7fe4f1a46bb26cbd1d3ee3e3dbc65ee85d5f927e650fceed88480afe827b0d1c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How do I store the polygon drawn on the map by a user to an object instance?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-22T13:42:08.592Z updated=2024-04-22T13:42:08.592Z -->

I have a workshop application users are using to select items, explore … but as well to

create new “shapes” (Polygons) that I want to write back to some newly created object instances or to existing object instances.

How can I save the polygon drawn by a user to an object instance ?

I’m using the Workshop’s map’s widget, but I know alternative exist.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-22T13:59:43.768Z updated=2024-04-22T14:07:49.709Z -->

There are multiple alternatives:

- Use the [Map application to draw the shapes](https://www.palantir.com/docs/foundry/map/shapes/) and use Action. There is one special configuration on the action, namely adding 2 type-classes on the Action’s field containing the geoshape, documented [here](https://www.palantir.com/docs/foundry/map/actions/) and [here](https://www.palantir.com/docs/foundry/map/integrate-actions/#shape-actions) so that the Action can write back the drawn polygon to an Object’s Geoshape property. From there you can just call the Action from the map itself after drawing a polygon.

Example below `Create a new area` is an Action

![image](https://canada1.discourse-cdn.com/palantir/original/1X/eddf87c94f1110a35a24713f645f710dc20c1b6a.png)

*Note: If you go for the map application, you can then embed the Map In Workshop, and even specify which actions should be displayed to end users.*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/147f29f3efee7e3f47405d5a1d84f3189e8b0b97_2_345x123.png)image1088×390 51.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/147f29f3efee7e3f47405d5a1d84f3189e8b0b97.png)

- Use the [Workshop’s Map’s Widget](https://www.palantir.com/docs/foundry/workshop/widgets-map/) output called `DRAWN GEOMETRY`. This is stored in a string variable, which you can process via a Foundry Function to extract the polygon (or any geo shape really) of interest. You can then call your Action with the output of this function. The Action should also have type-classes etc. as above. It can even be the same action

*Example function*

```
import { Function } from "@foundry/functions-api";

interface Geometry {
  type: string;
  coordinates: number[][][];
}

interface Feature {
  id: string;
  type: string;
  geometry: Geometry;
  properties: object;
}

interface FeatureCollection {
  type: string;
  features: Feature[];
}

export class MyFunctions {

    @Function()
    public transformFeatureCollectionInPolygon(geoShapeFeatureCollection: string): string {
        // Parse the string as a javascript object
        var parsed_geojson: FeatureCollection = JSON.parse(geoShapeFeatureCollection)
        // Keep only the polygons
        const polygons = parsed_geojson.features.filter((feature) => feature.geometry.type === "Polygon").map((feature) => feature.geometry);
        // Keep only the first polygon and serialize it 
        if (polygons.length > 0) {
            const firstPolygon = polygons[0];
            const output = {
                type: firstPolygon.type,
                coordinates: firstPolygon.coordinates,
            };
            return JSON.stringify(output);
        } else {
            // If no polygon is found, return an empty string. Alternative: Throw an error
            return ""
        }
    }

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/cb2de53bd1da2200d8669602680bc950325c4038_2_690x323.png)image1442×676 165 KB](https://canada1.discourse-cdn.com/palantir/original/1X/cb2de53bd1da2200d8669602680bc950325c4038.png)
