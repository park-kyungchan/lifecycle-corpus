---
title: "Replaying builds for non-incremental builds"
source_url: "https://community.palantir.com/t/5070"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bc0dddd60de8c7dd1fadd45dcf489c14e4768bbba1d3e75069e45163e17a43c6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Replaying builds for non-incremental builds

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-18T21:30:00.693Z updated=2025-09-18T21:30:00.693Z -->

We are currently using the “snapshot replace and remove” write mode in our pipeline, and there doesn’t seem to be a good way to clear the current output and replay the next run while keeping the write mode. Any suggestions?

We can’t really switch to the default write mode and switch back, because we have many datasets with this write mode and we would have to build the dataset twice, once in default and once in the “snapshot replace and remove” mode since switching write modes is a breaking change.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-09-18T21:35:51.077Z updated=2025-09-18T21:35:51.077Z -->

Is your pipeline incremental? If not and all the inputs are snapshot unfortunately we don’t currently support replaying on the snapshot replace and remove write modes. The workaround available would be switching write modes and switching back which I know is annoying for multiple datasets and this is an open feature request we are tracking.
