---
title: "Consolidating Row Pairs using Activate / Deactivate Flags"
source_url: "https://community.palantir.com/t/1148"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1a11a78dc715fa7249c10a6bc30f81faf847f22349ff647bdc1c831605719c29"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Consolidating Row Pairs using Activate / Deactivate Flags

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-26T20:08:30.998Z updated=2024-08-26T20:08:30.998Z -->

We have fault data coming with with the IDs for machines and fault types along with timestamps and active flags.

A activate/deactivate value of 1 corresponds to the fault turning active and 0 corresponds to the fault ending.

I’d like to to implement something that works to take something like the left blue table to the right brat green table

I’ve been trying to use windows and group bys but can’t figure out how to implement this logic using pipeline builder transforms.

Thanks!!

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/43d53e7e7d95e10eaa405fc159b89bb057006dc2_2_690x151.png)image970×213 16.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/43d53e7e7d95e10eaa405fc159b89bb057006dc2.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-26T20:34:36.515Z updated=2024-08-26T20:34:51.290Z -->

Hey @user you could try the pivot board where the pivot by column is the activate/deactivate column (the values are 0 and 1) and the group by column (where it says “Rows”) is Machine id

For the aggregation you can use First and under expression choose your Timestamp column

Let me know if you have any questions!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-26T22:04:51.301Z updated=2024-08-26T22:04:51.301Z -->

Correct me if I’m wrong, but I don’t think that approach would work if the same machine can report the same fault ID further down in the data, which is the case.

With the data sorted according to timestamp, the 1 row (activate) for a given machine and fault has to be paired to the next soonest 0 row (deactivate) of the same machine and fault code to be reported as one fault occurrence.

We might, for example, have something like this.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bd3735cca3de88001e3c6e1be0ed915d376d295b_2_690x98.png)image1139×162 14.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bd3735cca3de88001e3c6e1be0ed915d376d295b.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-27T19:29:34.297Z updated=2024-08-27T19:34:52.825Z -->

Hi @user yes my solution above only works with the first example. If you want to take into account repeated activations you should use the window function to get another column that ties together each start/end row pair.

You can try out having a sorted window by id (sorted by time) and use the row number expression.

After you have the row number, case based on the activate/deactivate being 1 (if it’s 0, make the row number null). This way, you can do a second window partitioned by id and sorted by time, where the expression takes the last of the row number (hence tying together the start/end pairs based on id and time). You can then use this new column combined with the machine id as a key to self join the dataset to get the start/end pairs

For the self join, I would filter your dataset based on the activate/deactive values so you have two datasets one of all the active and one with all the deactive and then join based on the new column above and the original id
