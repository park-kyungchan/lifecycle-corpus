---
title: "Documentation | Detailed card index > Rolling aggregate"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-rolling-aggregate/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Rolling aggregate

Rolling aggregates are typically used to “smooth” a series and show an averaged version of it. For each point in your series, a Rolling aggregate will calculate a new point based on your window function and aggregate method.

* As an example, if you choose a window size of one week and method `average`, each point will be calculated by finding the average value over the previous week.
* If you choose a window size of three days and method `sum`, then each point will be the sum of the previous three days.
* Windows are calculated by previous values up to and including that point.

## Input type

Time series

## Output type

Time series

### Example

![Rolling aggregate example](/docs/resources/foundry/quiver/card-rolling-aggregate.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |
