---
title: "Cherry-picking pipeline-builder merge proposal changes"
source_url: "https://community.palantir.com/t/234"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "595f4d99d39e2db684bb5cd60b062f4550f773ba0964c7d58b091767831c8cb3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Cherry-picking pipeline-builder merge proposal changes

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-15T19:48:59.332Z updated=2024-05-16T13:12:19.857Z -->

I was wondering what’s the best way to go about performing the equivalent of cherry picking / git-resetting some of the changes from a merge proposal? I was considering either rolling back changes through the history till I reach a point where I don’t need to cherry pick anymore and then go forward - or just make a new branch off of main and copy-paste the transforms from the current branch over. Is there a better way to do this that I could use?

---

<!-- post 2 group=Palantirians admin=True moderator=True created=2024-05-16T10:35:22.140Z updated=2024-05-16T10:35:22.140Z -->

I don’t think there’s an easy way to do this because cherry picking is removing some diffs from a set of diffs. But we treat saves as a capture of pipeline at that time, so you’d only be able to overwrite one state in time with another one.

Copy and paste is the best answer here.
