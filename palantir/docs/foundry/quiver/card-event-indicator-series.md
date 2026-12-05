---
title: "Documentation | Detailed card index > Event indicator series"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-event-indicator-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Event indicator series

An event indicator series creates a time series out of an event set indicating the number of events occurring at a given time.

* Only events with non-zero durations will be plotted.
* To manually shift the start or end time of the events, use the [time shift event set](/docs/foundry/quiver/card-time-shift-event-set/) card to modify the input event set.

## Input type

Event set

## Output type

Time series

## Examples

![Event indicator series example.](/docs/resources/foundry/quiver/resource-events-series-indicator-example.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Unsupported |
