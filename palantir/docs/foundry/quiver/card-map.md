---
title: "Documentation | Detailed card index > Map"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-map/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Map

Visualize one or more object sets on a map. Maps are backed by geospatial data (geopoints, GeoJSON, and region codes) that can be charted in a variety of ways. You can find a detailed description of map layer configurations in the [Workshop map widget documentation](/docs/foundry/workshop-widgets/map/). For mobile or non-WebGL environments, see the [Map \[Legacy\] widget documentation](/docs/foundry/workshop-widgets/map-legacy/).

* Point layers plot each object at a specific location on the map.
* Clusters take a group of points and dynamically combine them based on zoom level.
* Choropleth layers can aggregate an entire region to plot shaded areas of the map.
* Line segments are used to connect multiple points using a collection of straight lines.

## Input type

Object set

## Output type

Object selection

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Unsupported |
