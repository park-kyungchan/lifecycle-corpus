---
title: "Early Commit Functions"
source_url: "https://community.palantir.com/t/2757"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3593d2c73e8e90d92f888b9a1cdd9b2a87150ce54fdc16c7c9869880cec6c101"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Early Commit Functions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-03T15:05:09.046Z updated=2025-02-03T15:05:09.046Z -->

I have three functions that progress an Object-Type through discrete processing stages (NEW > TAGGED > SUMMARY > COMPLETE).

Each function depends on some properties that are modified by the previous stage. Ex: TAGGED adds a “target stock quantity”, and SUMMARY uses that target stock quantity to come up with a distribution plan, etc.

Is it possible for me to execute all of these processing stages within a single function? Calling these sequentially from within a “wrapper” function by default doesn’t have the intended effect because the TAGGED Ontology Edits aren’t actually committed to the Ontology when SUMMARY function runs, so it finds no “target stock quantity”.

This works well using Automate on each sub-Function (like an assembly line) since the Edits are committed between Automate executions, but we’d like a manual “Full Process the entire thing” button for users in the front-end. Is there a way to do this? Some kind of “commit edits early” function, or similar? We’re using the normal Functions/Ontology TypeScript API, but could use the OSDK, if that provides an option.

Cheers,

Graham
