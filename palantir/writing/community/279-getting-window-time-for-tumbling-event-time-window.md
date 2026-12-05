---
title: "Getting Window Time for Tumbling Event Time Window"
source_url: "https://community.palantir.com/t/279"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f3bd6dba1087dafe0aa4628ff6165c4ba4b15f8a17d1a04282c7f82c66be361e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Getting Window Time for Tumbling Event Time Window

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-28T22:21:29.235Z updated=2024-05-28T22:21:29.235Z -->

When configuring a `Tumbling event time window` in the `Aggregate over window` board in pipeline builder, how can I output the “window time” for rows?

Example, if I set up a 1 hour distinct count aggregation, I want to know which hour the outputted counts correspond to.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-30T17:44:07.932Z updated=2024-05-30T17:44:07.932Z -->

I believe that currently there is no way to output the window time as specified. One way to easily tell what hour it is a part of is by adding a current timestamp transform right south of your aggregate over window transform though would that work?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-30T20:52:37.272Z updated=2024-05-30T20:52:37.272Z -->

Thank you @user Doesn’t the window use event time, not processing time? I don’t think the current timestamp would tell me anything

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-25T16:29:08.045Z updated=2024-06-25T16:29:08.045Z -->

Sorry I did not get notified for this reply. My solution will give you the processing time hour a record was emitted in which is what I assumed you were asking about.

With regards to your follow up, you can add a “Last” aggregate expression and then apply a column expression on this last Row in your group to get the event time column.
