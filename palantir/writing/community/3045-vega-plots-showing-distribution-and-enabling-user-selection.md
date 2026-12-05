---
title: "Vega plots - showing distribution AND enabling user selection"
source_url: "https://community.palantir.com/t/3045"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "90f8106f4554687fb43d29620ffd333d47a8fdb65071325a73d7e9e6a72a48db"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 7 regular posts); usernames omitted."
---
# Vega plots - showing distribution AND enabling user selection

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-04T11:08:28.128Z updated=2025-03-04T11:08:28.128Z -->

Is it possible at all to bin values and enable user selection on a chart (vega or not)?

I am binning values using a vega bar chart but selection is disabled, as [explained in the documentation](https://www.palantir.com/docs/foundry/quiver/cards-vega-plot/#i-am-unable-to-select-a-subset-of-an-axis-even-though-added-it-to-the-list-of-encodings-in-the-selection-parameter-what-is-causing-this).

Docs suggest pre aggregating data first - e.g. with pivot table or transform table - and then using a chart that supports selection. But is there anyway to bin values from the ontology?

> To enable selection over the y-axis, aggregate the data in Quiver first (using pivot tables, for example) before passing it into Vega.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-04T11:12:10.817Z updated=2025-03-04T11:12:49.253Z -->

Is it about charts in Workshop or Quiver?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-04T11:13:49.563Z updated=2025-03-04T11:14:32.515Z -->

I tried both with vega charts - I am flexible, so which ever product enables binning + user selection would work for me.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-03-04T13:32:52.937Z updated=2025-03-04T13:32:52.937Z -->

The vega chart in workshop allows defining an aggregation, or if the aggregation is not expressive enough you can also provide the data to the chart with a function.

Then using the vega-lite option, you can get the selection from the chart ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=13)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-03-04T13:49:07.107Z updated=2025-03-04T13:49:07.107Z -->

The vega aggregation is great, but it is not compatible with user selections.

From the documentation (link in my first message).

> Vega does not support selection over fields aggregated by Vega

I also add the vega config for completeness.

I think this is an aggregation because “x” applies a count of clients.

I mentioned that the documentation suggests pre aggregating the data before using vega, however, I am not sure what to use to bin values.

A function could work. I did not know that vega is compatible with FoO. Is there an example?

Thanks

```
{
  "data": {
    "values": $C
  },
  "mark": {
    "type": "bar",
    "clip": true,
    "color": "#62D4A8"
  },
  "encoding": {
    "x": {
      "aggregate": "count",
      "field": $C.client_name,
      "type": "quantitative",
      "axis": {
        "title": "Count of Clients",
        "format": "d",
        "labelExpr": "datum.value % 1 === 0 ? datum.value : ''",
        "grid": false,
        "ticks": false,
        "domain": true,
        "domainColor": "#ccc",
        "domainWidth": 2,
        "labelPadding": 10,
        "zindex": 1
      }
    },
    "y": {
      "bin": { "maxbins": 5 },
      "field": $C.kpi_2024,
      "type": "quantitative",
      "axis": {
        "title": "Total KPI (Binned)",
        "format": "$,.0s",
        "grid": false,
        "ticks": false,
        "domain": true,
        "domainColor": "#ccc",
        "domainWidth": 2,
        "labelPadding": 10,
        "zindex": 1
      }
    }
  }
}

```

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-03-04T14:07:10.179Z updated=2025-03-04T14:07:10.179Z -->

The function output should be a list of structs ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=13)

https://www.palantir.com/docs/foundry/workshop/widgets-vega-chart

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-03-04T14:16:47.358Z updated=2025-03-04T14:16:47.358Z -->

@user this is great, thanks!
