---
title: "Impact Analysis of Ontology Property Type Changes or Deletions"
source_url: "https://community.palantir.com/t/637"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0f4ef6ac000e24aa816677fa9e95c208edc66d8bb72e7524b9e29887dabc50e5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Impact Analysis of Ontology Property Type Changes or Deletions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-05T22:20:32.916Z updated=2024-07-05T22:20:32.916Z -->

In the Ontology Manager, it’s possible to see a list of downstream consumers for a given object type (Workshop Modules, Functions, Quiver Dashboards, etc.). Is there any way to see which downstream resources depend upon specific *properties* in order to facilitate analysis of whether deleting a property type (or changing its data type) might impact consumers?

Ideally, this sort of information would be show as part of the “Review edits” confirmation dialog, but to my understanding it currently is not.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-08T09:01:25.643Z updated=2024-07-08T09:01:25.643Z -->

Thanks for the feedback!  It is not currently possible to see this downstream provenance at a property level.  It’s a request we’re certainly interested in working on, but have careful tradeoffs to make about storage costs so don’t know when and if we’ll be able to prioritise it.

To understand a bit more your exact need, do you need just the list of places where the property is referenced (like you get for the object type overview) or information about whether it’s actually used (as in the usage tab)?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-08T09:55:40.558Z updated=2024-07-08T09:57:17.758Z -->

> To understand a bit more your exact need, do you need just the list of places where the property is referenced (like you get for the object type overview) or information about whether it’s actually used (as in the usage tab)?

The former! For example, if my “Flight” object has columns “Departure Time,” “Arrival Time,” and “Taxi Minutes,” and it’s used in a single Workshop application with an Object Table widget that only shows the “Departure Time” and “Arrival Time” columns, I’d like to be able to know that the “Taxi Minutes” column is not referenced anywhere in the Workshop, and therefore it should be relatively safe to delete. Information about whether it’s actually used is not necessary (and I suspect would be super complicated or even impossible to track).
