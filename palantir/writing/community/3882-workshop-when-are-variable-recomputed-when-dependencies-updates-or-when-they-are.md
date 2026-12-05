---
title: "Workshop - When are variable recomputed: When dependencies updates or when they are used in the view?"
source_url: "https://community.palantir.com/t/3882"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cd6e16660fd8a501d11280dac52d9c83e36e934eff5eea70a3f6ff0152351b41"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Workshop - When are variable recomputed: When dependencies updates or when they are used in the view?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-05-16T07:20:16.642Z updated=2025-05-16T07:20:16.642Z -->

In Workshop, when I display a variable 2 (e.g. a string variable in a metric card) that is coming from another variable 1 (e.g. an Object Set variable, aggregated to a string) in a metric card:

Is the variable 2 computed when the metric card is shown on screen ? Or is it computed when variable 1 updates, even in the background ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-05-16T18:18:39.986Z updated=2025-05-16T18:22:29.736Z -->

This is correct, variables in view mode (and in edit mode when the performance profiler is enabled, to mimic the view mode behavior) will only “automatically” recompute if they are directly, or via a downstream variable, used in a visible widget or layout.

This is true of all variable definition types! You may see a function backed variable execute more often than expected if it is somehow used by a downstream variable that is used by some visible widget or layout.***

The variable “recompute behavior”, available on variable definition types that may require async calculation, can be used to prevent this “automatic” (default) recompute behavior, in favor of more explicit recompute strategies which you will be responsible for triggering via recompute events when needed.

***Edit: there is a bug that has existed since Workshop introduced this “lazy variable evaluation” behavior where all variables backing layout state are considered visible, even if the layout is entirely not visible (and not just hidden due to it’s own conditional visibility variable hiding the section). This seems likely to be the cause if you notice extra functions executing.
