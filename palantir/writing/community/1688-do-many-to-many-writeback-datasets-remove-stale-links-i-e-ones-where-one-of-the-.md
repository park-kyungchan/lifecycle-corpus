---
title: "Do Many to Many Writeback Datasets remove stale links, i.e. ones where one of the objects is deleted?"
source_url: "https://community.palantir.com/t/1688"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d056962015543a5231fdbf2450ae0794caa673ea65e18f93c884423d02c44b9e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Do Many to Many Writeback Datasets remove stale links, i.e. ones where one of the objects is deleted?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-30T10:34:26.699Z updated=2024-10-30T10:34:26.699Z -->

Hi All,

I was wondering if a many to many writeback dataset removes stale links when one of the objects being linked is deleted, and if so, what’s the waiting window and/or what’s the condition that triggers the clean up event.

Semi related too, I was wondering if having too many stale links degrade performance for the ontology.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-31T17:19:17.328Z updated=2024-10-31T17:19:17.328Z -->

Hi [user],

I’m assuming you’re using Object Storage v2, and I’ll answer based on that since I don’t know the OSv1 answer. In general, writeback datasets are just a view into the state of the Ontology, and the objects system (Funnel) does not do any kind of cleanup regarding stale links, so they will appear in your materialization. These shouldn’t affect your performance massively unless they’re an overwhelming majority of your total data (think, more than 85% of your links are stale).

If you’re concerned about a buildup of stale links, I would recommend bundling deleting the associated links into the same action where you delete the object. That way, the cleanup will happen transactionally and you don’t have to ever worry about stale links appearing.

Best,

Carson Fleming
