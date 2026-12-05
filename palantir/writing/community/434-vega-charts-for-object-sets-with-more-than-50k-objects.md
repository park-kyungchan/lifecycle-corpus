---
title: "Vega charts for object sets with more than 50k objects"
source_url: "https://community.palantir.com/t/434"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9a93c2f82ac88d3ab616af1170f5b9af68b9394e9d83be32da1690a1506a3096"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Vega charts for object sets with more than 50k objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-14T01:01:50.828Z updated=2024-06-14T01:01:50.828Z -->

I’m trying to use the Vega board in Quiver to plot a bar chart with a threshold line (as offered in the template), but it looks like the object set feeding into it can only have a maximum of 50k objects. I see that the bar plot chart works fine at a higher scale (even in the millions) however, though it doesn’t meet my needs.

What options do I have for generating Vega charts with more than 50k objects, that ideally don’t require creating additional ontology entities? I don’t seem to be able to use transform tables either.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-14T08:10:08.914Z updated=2024-06-14T08:10:08.914Z -->

The 50k objects limit isn’t exactly on Vega charts: Vega plots accept data from transform tables which have a limit of 50k rows.

If you want to plot a bar chart, I imagine that you run an aggregation in the Vega plot configuration, such as counting different values of a grouped by property. You could do this aggregation upstream of the transform table instead: in an [expression materialization card](https://www.palantir.com/docs/foundry/quiver/cards-index-materializations/#expression), you would define the same aggregation, and then feed this smaller number of rows to the transform table, instead of all objects.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-14T19:37:37.294Z updated=2024-06-14T19:37:37.294Z -->

Transform tables and Vega plots load all the data into the browser, so there are scale limitations compared to other cards. As @user mentioned, we recommend filtering or pre-aggregate the data before feeding it into Vega, using cards of “Object set” or “Materializations” data types.
