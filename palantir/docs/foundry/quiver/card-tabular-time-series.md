---
title: "Documentation | Detailed card index > Tabular time series"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-tabular-time-series/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Tabular time series

Select a timestamp and a value column from an input transform table and return a time series.

## Input type

Object set, transform table

## Output type

Time series

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported\* |

\* In the transform table, this transform is called "group to time series", and must be performed on a date group and numeric group column (result of a group by transform).
