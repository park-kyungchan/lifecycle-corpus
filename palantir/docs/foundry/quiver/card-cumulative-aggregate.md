---
title: "Documentation | Detailed card index > Cumulative aggregate"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-cumulative-aggregate/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Cumulative aggregate

Cumulative aggregates allow you to display the cumulative value of a series, either over the entire length of the series or over a specific period of time. For example, if we had a series representing the dividend payout of Disney stock over time, we could use a Cumulative aggregate sum to see the running total of dividend payout as it grows with time.

* There is an **only accumulate over view range** toggle. By default, Cumulative aggregates will only calculate over the display range. If you would like to calculate the cumulative aggregate for the entire range of the series, switch this toggle to false.

## Input type

Time series

## Output type

Time series

## Examples

![Cumulative aggregate example](/docs/resources/foundry/quiver/card-cumulative-agg.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |

## See also

[Integral](/docs/foundry/quiver/card-integral/)
