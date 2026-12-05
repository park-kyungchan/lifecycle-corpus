---
title: "Documentation | Detailed card index > Periodic aggregate"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-periodic-aggregate/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Periodic aggregate

Periodic aggregates are similar to Rolling aggregates except that they downsample the data.

* If you have daily data and perform a Rolling aggregate using a window of one week with an average function, your chart will return a series with one point per day, with each point representing the previous week’s average.
* However, if you do a Periodic aggregate with a window of one week, your new series will have one point per week rather than one point per day.

## Input type

Time series

## Output type

Time series

## Examples

![Periodic aggregate example](/docs/resources/foundry/quiver/card-periodic-aggregate.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |

## See also

[Rolling aggregate](/docs/foundry/quiver/card-rolling-aggregate/)
