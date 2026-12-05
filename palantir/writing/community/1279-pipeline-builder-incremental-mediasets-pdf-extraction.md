---
title: "Pipeline builder incremental mediasets pdf extraction"
source_url: "https://community.palantir.com/t/1279"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dd7ec059e8c156fddb7fadf24d9640ddde641bea3dc6642e62c48978c60f77df"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 7 regular posts); usernames omitted."
---
# Pipeline builder incremental mediasets pdf extraction

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-13T20:53:30.127Z updated=2024-09-13T20:53:30.127Z -->

Hi,

Is incremental computation mode supported for media sets? I am not seeing the option under the media set icon in pipeline builder.

My workflow is pdf to text with OCR and then text to language model.

To avoid wasting tokens on documents that have already been processed I have created an intermediary dataset that holds the extracted text, written with append rows. Because OCR is not guaranteed to be deterministic, I need to key on file name. This works, but still involves extra OCR extractions on documents that have already been processed.

Also worth noting I am unable to extract the text from a media reference from a dataset due to permission issues.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-13T22:33:30.129Z updated=2024-09-13T22:33:30.129Z -->

Currently incremental media sets are not supported in Pipeline Builder (https://community.palantir.com/t/does-pipeline-builder-support-incremental-builds-off-of-a-mediaset/182)

If you’re using the use llm node you can also skip recomputing rows which will help you save time and costs: https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/#skip-computing-already-processed-rows

GPT4o in Pipeline Builder also supports vision and will roll out next week!

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-09T14:20:25.118Z updated=2024-10-09T14:20:25.118Z -->

Hi @user, the transform does not have to be in Pipeline Builder. As we put the workflow into prod, we may have to move the transform into code repositories.
