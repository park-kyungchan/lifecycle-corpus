---
title: "Fastmerge someone else's branch"
source_url: "https://community.palantir.com/t/5412"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "87e6064c8684ab5a97261f309162dfa6d2c74ffe01aa6bc5f0da4df4d8ca11a1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Fastmerge someone else's branch

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-11-09T23:37:35.843Z updated=2025-11-09T23:37:35.843Z -->

Currently trying to merge in a branch created by someone else. They are OOTO and the person that created the proposal is OOTO. The proposal itself has multiple cycles so have been attempting to do it from my local terminal by generating a token and doing a fastmerge on my local terminal but I keep getting a 403 permission denied saying I don;t have edit-branch permissions. Whats the easiest way to get these permissions?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-11-10T12:26:59.073Z updated=2025-11-10T12:26:59.073Z -->

Hi [user],

We are aware of these limitations and are actively working on a more flexible models for branches. For now, namespace (Space) owners should still be able to merge these branches by default. So you need a user with owner role permission on the space level - your stack admin should be able to help.
