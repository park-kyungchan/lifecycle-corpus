---
title: "Filling gaps in a timeline (days, weeks, week number, etc.)"
source_url: "https://community.palantir.com/t/1636"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a4839edc984f80b57cb0b2b43af582409f93d29487b9c47e35547be8ed9f39c3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Filling gaps in a timeline (days, weeks, week number, etc.)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-24T15:48:53.719Z updated=2024-10-24T15:48:53.719Z -->

I was wondering how to easily fill in gaps on a timeline.

I am basically looking to get 1 row per week and I have a input dataset which misses weeks. The input dataset has a “random” date in the week, a week number (of the year) and a year. But lots of gaps that keep changing and the dataset keeps updating. So not keen to have a massive lookup table over decades of weeks.

Goal is to get an output with a row per week and in each year starting with the earliest in the input and ending with the latest in the output. I then keep the other properties from the input as null if it is a missing week.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-24T16:07:58.273Z updated=2024-10-24T16:18:45.652Z -->

When you say the input dataset keeps changing, do past weeks/days get filled in or are filtered out? Or only future dates/dates past a certain time

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-24T16:22:24.746Z updated=2024-10-24T16:22:24.746Z -->

Don’t know. New rows may be added in terms of extending the timeline or rows can be added where we previously had blanks.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-24T21:35:38.358Z updated=2024-10-24T21:35:38.358Z -->

The solution that comes to mind is to extract the earliest and latest dates from your dataset and create a new table that contains all weeks between the earliest and latest dates and then join this with your original dataset to fill in the missing weeks. (Technically this is probably the look up solution you mentioned that you didn’t want to do but I don’t know if you can avoid doing a join)

You could also try using the Date sequence board (and specify the step unit as weeks) or sequence board to generate an array of dates and explode that to try and get what you’re looking for
