---
title: "Can an Agent prefill an action in Workshop for a user?"
source_url: "https://community.palantir.com/t/4211"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5844cfd81a293289a4c50e940e4a9c8cb22042a460138fa398ac507456c111cb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can an Agent prefill an action in Workshop for a user?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-13T13:57:40.589Z updated=2025-06-13T13:57:49.124Z -->

An agent can edit the current Workshop state - but can an Agent directly prefill an Action for a end user without setting up each property of the action as a separate variable (can be massive for large actions) ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-13T14:00:58.666Z updated=2025-06-13T14:02:31.359Z -->

Right now this isn’t something we support, but we are tracking and want to address this as soon as we have the space for it ![:crossed_fingers:](https://emoji.discourse-cdn.com/apple/crossed_fingers.png?v=14). What we’re thinking is offering the ability to prefill function or action tool parameters with application variables. If the values are prefilled, we won’t prompt the LLM to provide them.

Hmm, I may have mistinterpreted a bit, does this answer your question?
