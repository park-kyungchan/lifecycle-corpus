---
title: "How do overlay a time series chart and a bar chart onto the same graph in Quiver?"
source_url: "https://community.palantir.com/t/2840"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e2dc7ee33164651f7037e1f9b725b4f3f83b0256d592b010c30710ad1b58c778"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (17 of 17 regular posts); usernames omitted."
---
# How do overlay a time series chart and a bar chart onto the same graph in Quiver?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-10T18:25:24.155Z updated=2025-02-10T18:25:24.155Z -->

I’m doing a supply chain use case and I’m showing the inventory as a tabular time series (forecasting out using projected demand) but I also want to overlay on the same view the inbound and outbound shipment values day to day. How do I do this on the same graph?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-10T18:45:27.730Z updated=2025-02-10T18:45:27.730Z -->

Hi Dominic,

For your use case, we have the Overlay Chart card which allows you to overlay multiple bar/line charts on top of each other. Unfortunately however, time series charts are not supported for this.

What you can do instead is create a Categorical plot from transform table card, and convert that into a line chart. In the data column, you’ll want to group by the date column, and aggregate over the y column. Then in the display settings, convert the chart to horizontal display, and then switch the visualization type to line chart. You should then be able to overlay this line chart with your bar chart.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-10T18:51:52.409Z updated=2025-02-10T18:51:52.409Z -->

Thank you so much, will give this a try now and let you know how it goes.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-02-10T18:54:46.963Z updated=2025-02-10T18:54:46.963Z -->

Will I be using the “overlay chart” for the solution you mentioned? I’m not seeing that chart. Also, when I make the bar or line chart, I’m not seeing a way to add another plot onto that chart.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-02-10T18:58:25.453Z updated=2025-02-10T18:58:25.453Z -->

Oh I see the “categorical plot from transform table” card. Will try now to do both charts within that card.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-02-10T19:07:02.728Z updated=2025-02-10T19:07:02.728Z -->

Okay, the issue is that the charts are still not overlaying and also I can’t properly display both my inbound and outbound volumes in the same bar chart. It can be done properly in workshop by multiplying -1 to represent outbound volume, but in quiver I’m not seeing a way to make the outbound values negative.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-02-10T19:11:28.414Z updated=2025-02-10T19:11:28.414Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/41118d2deda3c2bfb4c5906a05559f43e99d060c_2_690x374.png)image1316×714 40 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/41118d2deda3c2bfb4c5906a05559f43e99d060c.png)

you should be able to add an overlay chart from the “Search cards” button at the top of the analysis.

I would first create each bar chart, then add both to the overlay chart.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2025-02-10T19:12:15.273Z updated=2025-02-11T09:01:06.635Z -->

yeah, I’m not seeing this.

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2025-02-10T19:13:41.214Z updated=2025-02-10T19:13:41.214Z -->

okay, question… why does this card show up when i click at the top “search cards”, but not when i’m in the canvas?

---

<!-- post 10 group=Palantirians admin=False moderator=False created=2025-02-10T19:14:42.532Z updated=2025-02-10T19:14:42.532Z -->

This is working now, but I still am hoping to find a way to make my outbound values represented as negative… i tried a formula but the chart is then saying “only simple aggregates allowed”

---

<!-- post 11 group=Palantirians admin=False moderator=False created=2025-02-10T19:17:35.899Z updated=2025-02-10T19:17:35.899Z -->

I’m not quite sure what you mean by the overlay chart not showing up in the canvas. The overlay chart should be viewable both from the “Search card” button, as well as in the next action of the bar chart.

In regards to showing the outbound values, you should be able to add a “Categorical formula plot” card, then multiply you bar chart by -1

---

<!-- post 12 group=Palantirians admin=False moderator=False created=2025-02-10T19:21:48.960Z updated=2025-02-10T19:21:48.960Z -->

Thank you! We got the negative values to work. As for the search cards, the overlay chart was not appearing when we were searching from the canvas, but when clicking on “search cards” at the top we were able to find it. I find this to be a regular occurrence that depending on what block I’m transforming off of or doing a visualization off of, that there is a much more limited set of options. Maybe even in the cases where I can’t create an overlay chart off of one of my canvas blocks, it can still appear in the search but shows greyed out, indicating that it can’t be built off of the input/previous data block.

---

<!-- post 13 group=Palantirians admin=False moderator=False created=2025-02-10T19:24:33.977Z updated=2025-02-10T19:24:33.977Z -->

just want to confirm what you mean by “searching from the canvas”. Do you mean the “new card” button from the canvas in the analysis contents?

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f8f07d9fbfcaa90fb5bd4df880cfce3e9fa453b9.png)image658×214 11.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f8f07d9fbfcaa90fb5bd4df880cfce3e9fa453b9.png)

---

<!-- post 14 group=Palantirians admin=False moderator=False created=2025-02-10T19:29:23.625Z updated=2025-02-10T19:29:23.625Z -->

No, I mean from this view:

[![Screenshot 2025-02-10 at 2.28.33 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/30560ed4d73ec8b66a64b533246d686fbd199768_2_690x403.png)Screenshot 2025-02-10 at 2.28.33 PM796×465 32.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/30560ed4d73ec8b66a64b533246d686fbd199768.png)

---

<!-- post 15 group=Palantirians admin=False moderator=False created=2025-02-10T19:34:26.679Z updated=2025-02-10T19:34:26.679Z -->

hmm it looks like you’re trying to add an overlay chart off of the next actions of the transform table. We only show supported cards off of the next actions of a given card.

So in this case, since Overlay charts only take charts as inputs, this card doesn’t show up in the next actions of the transform table card. You would first create the bar chart from the transform table, then you could create the overlay chart from the next actions of the bar chart.

---

<!-- post 16 group=Palantirians admin=False moderator=False created=2025-02-10T19:40:17.888Z updated=2025-02-10T19:40:17.888Z -->

Exactly, I understand that makes sense from a “what’s actually possible next” standpoint, but from a usability/non-expert standpoint, it would be SUPER helpful for it to still show up for it to be greyed out with instructions on how to actually use it or why it’s not available to use.

This specific scenario is maybe a little niche, but I use Quiver more than most people and run into this general scenario of not being able to find the card i’m looking for quite a lot. Granted, this was before you pointed out that I can probably always get the card I need if I just click “search cards” at the top. Anyways, we got everything we needed and are done! Thanks for the help!

---

<!-- post 17 group=Palantirians admin=False moderator=False created=2025-02-10T19:43:58.102Z updated=2025-02-10T19:43:58.102Z -->

No problem, appreciate the feedback Dominic!
