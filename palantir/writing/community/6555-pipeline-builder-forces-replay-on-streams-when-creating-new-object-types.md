---
title: "Pipeline builder forces replay on streams when creating new object types"
source_url: "https://community.palantir.com/t/6555"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5563dedc7738ce34aeaed8084017dd0946e75d2dabe77d38186ebc698e80e7e1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Pipeline builder forces replay on streams when creating new object types

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-05-06T11:27:22.098Z updated=2026-05-06T11:27:22.098Z -->

Hi team, in Pipeline builder, I have an existing stream pipeline that is running, and I wanted to modify it to do two things:

- Create a new column

- Then, after that, create a branch in my pipeline where I select certain column, then create a new object type

When I did this, the proposal forced me to select a replay strategy. Why couldn’t I just continue the stream without replaying anything? I would expect the new object type to just pick up in the current stream.

Once I remove the branch and the new object type, it did not require me to replay in the proposal.
