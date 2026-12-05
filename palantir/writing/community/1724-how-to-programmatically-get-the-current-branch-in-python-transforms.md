---
title: "How to programmatically get the current branch in Python transforms?"
source_url: "https://community.palantir.com/t/1724"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2614bd994ae0a881fa45a29c3dd8ba45f5b5b04e771ebfb8bb5d990ab0e62f25"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to programmatically get the current branch in Python transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-31T20:03:22.593Z updated=2024-10-31T20:03:22.593Z -->

I have a Python script and I want to set certain environment variables dependent on the current branch that I am in. Is there a way to programmatically determine the current branch of the repository using Python?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-31T20:04:25.695Z updated=2024-10-31T20:04:25.695Z -->

The TransformOutput has the branch as a property.
