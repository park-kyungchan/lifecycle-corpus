---
title: "Documentation | Visual display > Waterfall chart"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/waterfall-chart/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Waterfall chart

The **Chart: Waterfall** widget visualizes how values contribute to a running total. Configure series from object sets, then group their metrics automatically by a property or define custom metric groups.

## Configure a series

To add data to the chart:

1. Add a series and select its **Object Set**.
2. Choose a grouping mode:
   * **Auto Metric Group:** Select a **Grouping property** and configure the metric to calculate for each group. Use **Exclude Empty Buckets** to omit groups with no data.
   * **Custom Metric Groups:** Define each metric and its **Metric Label** individually.
3. Configure the series display options. For a standard series, set **Series Label** and **Series Color**. Enable **Show total** to display a total with its own label and color.

You can add multiple series. Metrics in different series with the same label have their bars stacked. Totals with the same label are also stacked.

## Segment an automatically grouped series

For an automatically grouped series, select **Use segmented** and choose **Segment by property type** to divide each group into segments. Use **Segment Display Overrides** to set colors for specific segment labels.

## Configure the chart display

Use the display options to control how the chart appears:

* **Draw Connecting Lines:** Show lines between bars to make changes in the running total easier to follow.
* **Show Legend:** Display the chart legend.
* Configure the horizontal axis to keep the original order or sort by key or value, in ascending or descending order.
* Configure the vertical axis bounds automatically, with static values, or with number variables. You can also format the numeric values.

The waterfall chart uses a linear vertical axis; logarithmic scaling is not supported.
