---
title: "Documentation | Detailed card index > Sample"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-sample/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Sample

Sample is used to resample an existing series at a constant frequency. This can be used in two primary scenarios:

* Data is coming in at a constant rate (such as daily), but some days no data was recorded. Rather than having gaps in the data, you can use Sample to resample at a daily rate to produce a complete series.
* Data is coming in at a constant rate (such as daily), but you would like a series that has data at a different rate (such as hourly or weekly).

Sample calculates its new points by using [interpolation](/docs/foundry/quiver/cards-interpolation-usage/#sample) between the existing data.

## Input type

Time series

## Output type

Time series

### Example

![Sample example](/docs/resources/foundry/quiver/card-sample.png)

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |
