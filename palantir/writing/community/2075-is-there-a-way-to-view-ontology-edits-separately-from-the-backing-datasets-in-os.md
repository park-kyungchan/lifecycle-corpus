---
title: "Is there a way to view ontology edits separately from the backing datasets in OSv2?"
source_url: "https://community.palantir.com/t/2075"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2e571d2a862b82455a3fe02a163f3fbbe023e1d6a8284a00927872a84b99dc62"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Is there a way to view ontology edits separately from the backing datasets in OSv2?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-03T01:33:55.238Z updated=2024-12-03T01:33:55.238Z -->

Hey all,

Is there a way to view what ontology edits have been made to a specific object versus the backing dataset? I’d like to debug why certain changes I’m making to the backing dataset are not reflected in the materialized object. I assume it’s because at some point those properties were edited but it’d be nice to know this for a fact.

I’d almost like a “git diff” view that makes it easy to see just the changes (ontology edits) that have been made directly in OSv2, instead of seeing the sum of backing dataset + changes.

Unfortunately I do not create history/log objects for the object types I’m interested in.

I’m sure I could build out a one-off pipeline to diff the backing datasets and the materialized object dataset but this is a very expensive way to try and reverse engineer the state that I assume is already persisted in OSv2 somewhere. I believe there would also be certain limitations that approach would hit, such as it being impossible to tell if an object was constructed initially through a backing dataset or through an ontology edit.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-03T15:59:55.405Z updated=2024-12-04T13:35:02.173Z -->

The main way to enable this workflow in OSv2 is by enabling history tracking:

https://www.palantir.com/docs/foundry/object-edits/user-edit-history/

Since you mention that you didn’t configure history, your options are likely:

- going through the latest transactions of the materialization dataset to check what changes were appended to it

- diffing the dataset and the materialization

By looking through the edits resolution mechanism https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/#strategy-1-apply-user-edits-default it should be possible to piece together whether an object was created via an edit or through the pipeline (e.g. if an object doesn’t in the backing dataset but still exists in the materialization, then it was likely created via a user edit because it would otherwise also disappear from the materialization)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-04T13:35:29.187Z updated=2024-12-04T13:35:29.187Z -->

Ah yes, thanks! I’ve made edit to correct this

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-09T01:00:55.201Z updated=2024-12-09T01:00:55.201Z -->

Ack, thank you. Sounds like the answer is that I should be turning on user edit history early and often.
