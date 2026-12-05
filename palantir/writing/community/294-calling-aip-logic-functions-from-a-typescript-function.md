---
title: "Calling AIP logic functions from a Typescript function"
source_url: "https://community.palantir.com/t/294"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0c7870285e5dd95cf9189499d498af6bd6dc0ce9bd785d1d2575938a75fd7ee3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Calling AIP logic functions from a Typescript function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:28:15.296Z updated=2024-05-31T15:28:15.296Z -->

I have a use case where I’m hoping to call 3 AIP logic functions from a Typescript function, then perform some further computation based on the results output from the AIP logic functions.

Is this possible?

Additionally, if any of the AIP logic functions were to require more than 30-45s to execute, would this cause the Typescript function to timeout?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-08-28T10:23:56.296Z updated=2024-08-28T10:23:56.296Z -->

This is now possible. See https://www.palantir.com/docs/foundry/functions/query-functions/
