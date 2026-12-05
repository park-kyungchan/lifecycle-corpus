---
title: "Documentation | Detailed card index > Coalesce"
source_url: "https://www.palantir.com/docs/foundry/quiver/card-coalesce/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Coalesce

Returns the first input value that is not null, or null if all inputs are null. Can be useful to cast potential null values to a defined value. To do this, select **Manually input (string/number/date/boolean)** as the input array configuration. As the first array value, use a variable input to select a card or column value that is potentially null.  As the second array value, use a static input to manually define a non-null "fallback" value for cases when the first value is null.

## Input type

Number, string, time, boolean, number array, string array, time array,

## Output type

Number, string, time, boolean

## Usage information

| Functionality | Availability |
| --- | --- |
| [Standard Quiver card](/docs/foundry/quiver/core-concepts/#cards) | Supported |
| [Transform table transform](/docs/foundry/quiver/cards-transform-table/) | Supported |
