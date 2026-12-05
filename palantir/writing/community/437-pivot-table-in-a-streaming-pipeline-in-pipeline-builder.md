---
title: "Pivot table in a streaming pipeline in Pipeline Builder?"
source_url: "https://community.palantir.com/t/437"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bfe3792edd08ca0e1825fa62b038266841c988cf4e11f32d18129e46dc55d59f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pivot table in a streaming pipeline in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=True moderator=False created=2024-06-14T12:34:43.237Z updated=2024-06-14T12:34:43.237Z -->

In a streaming Pipeline Builder pipeline, which transforms should I use to pivot a table and aggregate according to a Grouping ID that needs to be unique at the ontology level ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-14T14:19:49.706Z updated=2024-06-14T14:19:49.706Z -->

Hi there, could you elaborate on what you mean by “pivot a table”? However you can use the “Aggregate Over Window” transform to aggregate over a particular window for a given grouping ID.
