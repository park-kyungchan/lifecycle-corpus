---
title: "What is the role for creating marking groups?"
source_url: "https://community.palantir.com/t/6534"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "24d38fccfd3b05951122c4cbde6af722b91bed80e1e7a140a2f85cb2ebfa8ba2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What is the role for creating marking groups?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-05-01T16:27:23.660Z updated=2026-05-01T16:27:23.660Z -->

What is the role for creating marking groups?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-05-01T16:48:46.778Z updated=2026-05-01T16:48:46.778Z -->

This is not a role in account settings, but is handled in control panel.

Visit control panel → Organization Permissions. By default, the marking creation and manipulation is handled via “Manage marking categories for the organization”

Create a custom role that is has only this ability.

Note that default roles cannot be edited, and “Manage marking categories for the organization” is under Data Governance Officer and Organization Administrator. If the desire is to change this, revised roles should be made to serve these purposes but omit “Manage marking categories for the organization.”

Also confirm that no other custom roles contain “Manage marking categories for the organization” unless desired.
