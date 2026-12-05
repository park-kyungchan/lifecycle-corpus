---
title: "How to delete all object edits programmatically / automatically"
source_url: "https://community.palantir.com/t/1749"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "775488bbffd534971454b6b227abdd7e27178d1dbf2ede6ab2204d4b4a368578"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to delete all object edits programmatically / automatically

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-04T22:55:34.186Z updated=2024-11-04T22:55:34.186Z -->

We have objects that we would like to periodically, automatically delete all edits on. The resolve conflict options are not robust enough for delete/creation situations.

We could run automate and functions to try undo/revert to the desired state (no edits) however, that just seems like stacking edits on top of edits to try get rid of edits, and its a little much.

We have been snopping around for the API in OMA but it is pretty elusive and complicated.

Thanks,

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T22:37:13.677Z updated=2024-11-15T22:37:13.677Z -->

(These aren’t the best ideas but just throwing them out there)

My first thought is running the API in OMA in a transform on a schedule to get rid of edits but another idea could be having a primary key that changes on a schedule whenever you need to “clear” the edits. For example, using the timestamp or something unique to change the pk so that OMA doesn’t know to apply the edits on these “new” objects

These aren’t great ideas but curious what other people think
