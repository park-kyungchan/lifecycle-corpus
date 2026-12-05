---
title: "JDBC vs Directory for large ingestion?"
source_url: "https://community.palantir.com/t/1515"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "69444a02231413d008edb8d19b455720746fba99d1ccda5fd2a5abb05f0f1cc8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# JDBC vs Directory for large ingestion?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-11T02:54:42.866Z updated=2024-10-11T02:54:42.866Z -->

Hey,

I need to ingest many TBs of data and I have the option of either pulling from JDBC or pulling from some flat files. Let’s assume in this case that 1) The JDBC ingest can be pulled incrementally (so I can do smaller batches) and 2) the backing source is beefy enough to support the amount of queries we will make.

At this scale, I would think that directory would make a lot more sense, here’s my line of thought:

1. For JDBC, we first have to write files to disk - and at the scale we’re going it becomes non trivial cost

2. Additional deserializaiton/serialization costs that are non trivial

3. As such, I assume it would be much more intensive w.r.t. to memory

4. Not bottlenecked on backing JDBC source for data extraction

Am I missing any key points? Any reasons that are pro for JDBC?

I’m mostly talking about Agent (vs. Direct Connection) but curious if the above still holds true - i.e. in the Direct connection is there reasons to choose JDBC?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-11T08:29:46.659Z updated=2024-10-11T08:29:46.659Z -->

In general we recommend against using the directory source type (pulling directly from the filesystem of the agent host) since that will never be able to scale horizontally and is limited to the memory/CPU of the host machine running the agent. If you do want to sync the data as files, you should be able to find a file-based option that is compatible with direct connection or agent proxy runtimes (e.g. a samba share, putting the data into a cloud storage bucket, etc.)

To answer your question though, I tend to agree with Nico that pulling in files is likely faster but depends on the specifics.
