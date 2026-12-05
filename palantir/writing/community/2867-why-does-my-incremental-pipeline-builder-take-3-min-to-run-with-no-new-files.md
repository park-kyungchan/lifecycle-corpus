---
title: "Why does my incremental pipeline builder take 3 min to run with no new files?"
source_url: "https://community.palantir.com/t/2867"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "02a8e9a4695caa1565f946827bc3ec798b7166f84328810ad838473ba9292a1b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Why does my incremental pipeline builder take 3 min to run with no new files?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-12T19:01:25.033Z updated=2025-02-12T19:01:25.033Z -->

I have a Pipeline Builder with an incremental dataset coming in and only incremental datasets being outputted. When the incremental input dataset contains no new files and I run/deploy the pipeline, the build still takes ~3 minutes in “Running” mode before aborting due to “Job succeeded but no transaction was committed. The transaction may have been aborted because there were no new files to add.” The aborted transaction is expected given no new files to process in the input, but why does the pipeline run for 3 minutes before aborting?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-12T20:11:57.575Z updated=2025-02-12T20:11:57.575Z -->

Hey, the additional 3 minutes is likely due to the fact that there’s additional overhead like waiting in the resource queue and initializing the Spark application before determining whether new data is present in your inputs / whether a new output transaction is required.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-12T20:14:04.060Z updated=2025-02-12T20:14:04.060Z -->

Thanks @user! The 3 min is after “Waiting for resources” / “initializing” has completed though

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-02-12T20:27:11.182Z updated=2025-02-12T20:27:11.182Z -->

Got it. There is also some Spark work being performed here – the build essentially runs the computations and then checks if the output dataframe is empty. If it is, then the output transaction is aborted.

Usually this should be pretty quick if there isn’t any new data, but if you have other static datasets being read and/or a large number of input txns then this *might* cause your build to run for longer. The work being done here is a bit non-trivial, so I’m guessing that’s why it’s taking a bit of time.
