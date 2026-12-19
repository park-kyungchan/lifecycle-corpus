---
title: "Documentation | Filtering and selection > Date input"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/date-input/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Date input

The **Date input** widget lets users enter a single date or a date range. Use it to capture dates in Workshop variables. To capture a time as well as a date, use the [Date and Time Picker](/docs/foundry/workshop-widgets/date-time-picker/).

## Configuration options

Configure the selection type and the variables that store the dates:

* **Label:** Enter the text to display above the input.
* **Selection type:** Choose **Single** for one date or **Range** for a start and end date.
* **Date value:** Select the date variable that stores the selected date when using **Single**.
* **Start date value** and **End date value:** Select the date variables that store the range boundaries when using **Range**.
* **Date format:** Choose the format for displaying and entering dates. The default format uses the user's locale.
* **Set to undefined on input clear:** Enable this option to let users clear the date even when the variable has a default value. When disabled, clearing an input with a defined default value keeps the current selection.

Set default values on the date variables to initialize the selection. You can use the selected dates in [object set filter variables](/docs/foundry/workshop/object-set-filter-variables/) to filter data shown elsewhere in the module.

## Save the selected dates

Enable [state saving](/docs/foundry/workshop/state-saving/) for the output variables to let users save and restore the selected dates.
