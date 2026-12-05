---
title: "Using object set defined in embedded module"
source_url: "https://community.palantir.com/t/1069"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4e3734b887ac70c4be4e3948636a545203e1c31ae8f2f4c63eb5ce69c6eb2696"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Using object set defined in embedded module

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-19T17:35:22.048Z updated=2024-08-19T17:35:22.048Z -->

Hi!

I have two workshop modules A, B.

B is embedded in A

I want to use a object set that is defined in B, in A.

I see in the documentation that recalculation done in a child module is not reflected in the variable that is mapped from the parent module. Is there any way to work around this?

I am specifically trying to get the output of an embedded vertex graph in B, normal filters spit out a filter object so I can pass that but vertex doesn’t have a filter output.

Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-20T13:49:48.805Z updated=2024-08-20T13:49:48.805Z -->

Yeah currently have it so that the child object set is exposed but the issue is that default variable values & recalculations dont get pushed to the parent.

See last paragraph of docs:

https://www.palantir.com/docs/foundry/workshop/embedded-modules/
