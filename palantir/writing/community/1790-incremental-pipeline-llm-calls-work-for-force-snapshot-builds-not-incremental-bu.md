---
title: "Incremental pipeline LLM calls work for force snapshot builds, not incremental builds"
source_url: "https://community.palantir.com/t/1790"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dfb68e00f60c3cf7c8bedbc561eeb49ce7036e6951986a2bd54fbfda94ebc096"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Incremental pipeline LLM calls work for force snapshot builds, not incremental builds

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-07T15:32:34.316Z updated=2024-11-07T15:35:47.516Z -->

I have an incremental pipeline with two LLM calls 1) to assign a set of “tags” and 2) then based on the tags assign a threat score. when I snapshot build the tags extract just fine, but when new rows are appended the llm calls are null. The LLM calls work correctly in preview as well. Any advice here?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-07T15:36:19.513Z updated=2024-11-07T15:36:19.513Z -->

Hello! Are you seeing anything interesting in the build logs for the incremental builds?

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2026-09-21T12:19:14.768Z updated=2026-09-21T12:19:14.768Z -->

How do you snapshot ? Do you use semantic_version or something else ?

In incremental, if you add new columns, the values for the old rows remains “nulls”. Hence it might not be specific to LLMs, but to how you handle incremental builds.

Bumping the semantic version should be sufficient to solve the problem. If not, more information would be helpful to help you ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=15)
