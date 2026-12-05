---
title: "Workaround to skip \"replay on all input data\" for first deployment of incremental pipeline"
source_url: "https://community.palantir.com/t/3660"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a9bd2b484ff71f6311240ae474f1d7634e220b0c8b7acc6e6c39d884544c72dc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Workaround to skip "replay on all input data" for first deployment of incremental pipeline

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-24T12:43:02.811Z updated=2025-04-24T12:43:45.253Z -->

Hello,

We have a dataset with 100 million append-only files (not kidding) that we want to use as an input to an incremental pipeline.

We have been unable to deploy this pipeline initially because since the output is empty, there is no first transaction to compare logic versions to, which triggers the bad path of `could not run incrementally` → replay from start of input data → spark OOM.

We really don’t care about the existing 100 million files for this pipeline (although that data is important for other workflows, so we can’t nuke the input dataset). Is there any way to manually commit an empty snapshot transaction to the output dataset, and set it to the current eddie logic version so that we can circumvent the forced replay?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-24T13:29:46.143Z updated=2025-04-24T13:29:46.143Z -->

Hey, you might be able to try the filter files transform. If you don’t care about the old data, could you make a new dataset?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-24T14:13:12.843Z updated=2025-04-24T14:19:51.444Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/552fc9bdde192edc58df58e48491db465e68945c_2_690x322.png)image1656×774 44.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/552fc9bdde192edc58df58e48491db465e68945c.png)

Is there meant to be a “Filter Files” transform? If so, I’m not seeing it, or am I not looking in the right place? That sounds like exactly what we’d want!

As for creating a new dataset, the input is written to by a Data Ingest associated with a “pointer” to an external system. If we set up a new Ingest it will necessarily involve creating a new “pointer” that might be out of line with the existing - so I don’t think that is an option for us

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-24T14:36:19.880Z updated=2025-04-24T14:36:19.880Z -->

Ah yes, you’d need to do it on a raw files dataset - if you have this coming from an ingest it might not be an option for you.

Hm, is scaling your compute to have large memory an option?
