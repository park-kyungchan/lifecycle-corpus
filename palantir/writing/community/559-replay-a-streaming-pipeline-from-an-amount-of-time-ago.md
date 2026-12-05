---
title: "Replay a streaming pipeline from an amount of time ago"
source_url: "https://community.palantir.com/t/559"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6150b121c84df7210983d48fb09b8b5eefe5bb0a19c602096dae77028c446c94"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Replay a streaming pipeline from an amount of time ago

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-28T13:09:49.349Z updated=2024-06-28T13:09:49.349Z -->

When you replay a streaming pipeline from an amount of time ago, do you lose the already-processed data from before that time window? For example if I have a pipeline with an output object type. The pipeline has been running for a week, so I have object A in the ontology from 5 days ago. If I replay the pipeline from 2 days ago, does object A disappear from object explorer? Or does object A just not get *reprocessed* with whatever pipeline change may or may not have affected it?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-28T14:42:28.780Z updated=2024-06-28T14:42:28.780Z -->

Hey @user! From the docs : “When you replay a pipeline, all data in the output stream is lost. If you wish to retain the data from the previous stream, you can direct the output to a new destination.”

https://www.palantir.com/docs/foundry/pipeline-builder/outputs-deliver-pipeline/#redeploy-vs-replay

This won’t delete your object though

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-28T18:37:32.078Z updated=2024-06-28T18:37:32.078Z -->

So the object would still persist?

What would directing the output to a new destination look like? Swapping the pipeline output for a new stream so that you still have the old output?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-28T21:26:45.054Z updated=2024-06-28T21:26:45.054Z -->

Yes the object won’t be deleted.

You could create a new streaming output with the replay if you didn’t want to delete the data from the original dataset
