---
title: "Documentation | Detailed card index > Linked event set"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-linked-event-set/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Linked event set

Create an event set by starting from a base object and finding related objects through Ontology-defined links (also referred to as a [search around](/docs/foundry/quiver/objects-import-linked/)). Multiple layers of object relations can be traversed to build an event set of the desired type, and then the event set can optionally be filtered. Set the start and end timestamps for the events by specifying which object properties hold this data in the **Events configuration** settings in the **Data** tab of the editor panel. A linked event set can also be created from a starting time series. In this case, the [root object](/docs/foundry/time-series/time-series-concepts-glossary/#sensor-object-type) of the time series will be used as the base object. Linked event sets are object-based, so the event tooltips are populated using data from each object.

## Input type

Object or time series

## Output type

Event set

## Examples

![Linked event set example.](/docs/resources/foundry/quiver/resource-event-set-linked.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Unsupported |
