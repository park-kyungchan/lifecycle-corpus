---
title: "Can you create logs for AIP Logic?"
source_url: "https://community.palantir.com/t/1893"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f5c23a807576a0915f4f8c53cdb45eb4897207958cce20afb77663d11b39377f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can you create logs for AIP Logic?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-15T16:59:47.442Z updated=2024-11-15T16:59:47.442Z -->

Wondering if there’s something akin to action logs but for AIP logic for archival/triage purposes

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T17:12:20.580Z updated=2024-11-15T17:13:26.778Z -->

Yes, Logic has a run history (the arrow icon weaving between crosses and ticks  in the sidebar) that will let you view all of a function’s executions in the platform.

It lets you see:

- The specific inputs the function was called with

- The detailed debugger that shows all of the intermediate values and LLM interactions

- Any ontology edits that were made

- The return value of the function

It currently has some restrictions:

- Only for the current user (you can only view your own executions)

- These are ony retained for 24 hours

But we are working on removing them right now.
