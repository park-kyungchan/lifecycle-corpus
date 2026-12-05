---
title: "Dynamically Change Default Timestamp Provided"
source_url: "https://community.palantir.com/t/286"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f1d7b6961108e0e2ecf152ece74e6a465f3063077a71c27d670aaf1cce38aa2d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Dynamically Change Default Timestamp Provided

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-30T13:57:02.212Z updated=2024-05-30T13:57:02.212Z -->

Hey folks, I have an action that takes in a start timestamp and an end timestamp. I would like to configure defaults so that when a user changes the start timestamp, the end timestamp automatically updates to some specified time after (though the user can choose to change this default). I can do this pretty easily in workshop but I find it difficult to specify this logic in the action form/access the form entries as variables in workshop to do this. Is there a better way I can achieve this directly in the action specification?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-28T09:15:29.863Z updated=2024-11-28T09:15:29.863Z -->

Is it simply for a better user experience, or are you concerned that the submitted end timestamp could be before the start timestamp?

In the latter case, you could convert your action to be function-backed and [throw a user-facing error](https://www.palantir.com/docs/foundry/functions/user-facing-error/) to ensure such invalid timestamps can never be submitted.

In both cases, I agree with Taylor that creating your own form in Workshop would give you the flexibility you need.
