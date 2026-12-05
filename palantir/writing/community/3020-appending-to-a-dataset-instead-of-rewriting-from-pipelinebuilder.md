---
title: "Appending to a Dataset (instead of rewriting) from PipelineBuilder"
source_url: "https://community.palantir.com/t/3020"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "473d4e9eafe4ac13e5a95e5499a332f0acec21ec0a501bc3b8da0f498dac3ae0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Appending to a Dataset (instead of rewriting) from PipelineBuilder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-28T20:55:16.906Z updated=2025-02-28T20:55:16.906Z -->

I have a pipeline that takes in as input a series of pdfs that are manually uploaded via a workshop front-end. As new pdfs come in, I want to maintain the existing dataset and append the new media sets. It seems that Pipeline Builder does not have functionality for appending to a dataset rather than repopulating it completely?

Does anyone know of a workaround?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-28T22:48:24.279Z updated=2025-02-28T22:48:24.279Z -->

PipelineBuilder does support incremental datasets (and therefore the ability to append), take a look here for the docs: https://www.palantir.com/docs/foundry/building-pipelines/create-incremental-pipeline-pb

Pipeline Builder does not yet support incremental media sets, for that you’ll need to use python transforms. See this community post information on incremental media sets: https://community.palantir.com/t/pipeline-builder-incremental-mediasets-pdf-extraction/1279
