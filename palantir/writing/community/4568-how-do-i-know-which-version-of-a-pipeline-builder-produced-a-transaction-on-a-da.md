---
title: "How do I know which version of a pipeline builder produced a transaction on a dataset?"
source_url: "https://community.palantir.com/t/4568"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9f536910026dc47d820c773c51e0e359fc1593288e839f664b7ff0ea3d78c22f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I know which version of a pipeline builder produced a transaction on a dataset?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-23T13:29:15.662Z updated=2025-07-23T13:29:15.662Z -->

I have a pipeline builder’s pipeline that creates a few datasets.

I regularly update this pipeline builder, hence because the dataset is on schedule, I get transaction created by the different historical version of the pipeline builder.

For multiple reasons (debugging, auditing, etc.) I want to know which version of a pipeline builder produced a given transaction of a dataset.

How can I get this information ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-23T14:20:28.066Z updated=2025-07-23T14:20:28.066Z -->

If you look at the history of the output dataset, you should be able to view the job spec for a particular build. The job spec should specify a source provenance struct which will contain the pipeline rid and version ID that was used for the build!
