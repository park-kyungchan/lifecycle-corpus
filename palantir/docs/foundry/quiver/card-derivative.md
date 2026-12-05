---
title: "Documentation | Detailed card index > Derivative"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-derivative/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Derivative

The Derivative plot shows the rate of change at each given point in the selected input series.

* The default is to calculate the rate of change per second. This can be changed to several other options, which affect only the y-axis units and not the shape of the curve.
* Derivatives are useful for identifying when the slope of a series is flat (that is, not changing). To find periods where a series is not changing, you can do a [Time Series Search](/docs/foundry/quiver/card-time-series-search/) for periods when the derivative of the series is close to zero.

## Input type

Time series

## Output type

Time series

### Example

![Derivative example](/docs/resources/foundry/quiver/card-derivative.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |
