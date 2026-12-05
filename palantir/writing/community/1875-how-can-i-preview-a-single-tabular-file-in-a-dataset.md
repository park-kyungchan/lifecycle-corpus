---
title: "How can I preview a single tabular file in a dataset?"
source_url: "https://community.palantir.com/t/1875"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0ba7fc9086101d22b264ee33dfe15ee8897ea4cd2b216222d4ff46599cb28b91"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I preview a single tabular file in a dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-14T13:02:00.175Z updated=2024-11-14T13:02:00.175Z -->

I’ve got a dataset with MANY tabular files. They are in parquet but they don’t all have the same schema. My workflow includes analysing specific files before the downstream processing pipeline is executed.

We are talking MANY files so breaking this dataset into one dataset per file is impossible, impractical, and actually DDoSes Foundry.

Do you have any recommendations?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-14T13:34:01.218Z updated=2024-11-14T13:34:01.218Z -->

Would it be an option to automate isolating the data that needs to be analyzed in a separate transform by reading files one by one instead of applying a schema directly on the input dataset?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-14T13:42:08.061Z updated=2024-11-14T13:42:08.061Z -->

Yeah, that’s the backup plan. But triggering a transform is a really frustrating road-bump for users… so ideally I’d have a workflow as responsive as opening a past transaction in Contour.

My more hacky solution is to trigger a compute module function which pushes that single file into a new branch and starts an analysis on that.
