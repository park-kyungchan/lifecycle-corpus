---
title: "How to query/generate the code equivalent of a pipeline builder dataset"
source_url: "https://community.palantir.com/t/3547"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fe88b56abdd2e56ce92e575f4838b4d3247933243034aa289ed80bbc4c642ae7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How to query/generate the code equivalent of a pipeline builder dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-15T17:50:43.347Z updated=2025-04-15T17:50:43.347Z -->

Is there a way to get the code equivalent that is used to create a certain data set? Pipeline builder provides a large json output with a lot of metadata, but is there a better way to get the analogous code for a pipeline builder data set?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-15T17:54:55.193Z updated=2025-04-15T17:55:11.480Z -->

Hey @user !

Let me know if either of two are what you’re looking for:

- 

You can try exporting your entire pipeline to java and use the code that’s generated. This doesn’t support all transforms/expressions though (eg. media/geo functionality/etc.) so you might need to manually make some changes after the export **https://www.palantir.com/docs/foundry/pipeline-builder/export-pipeline/**

- 

If you don’t need to exact code and only need the logic, you can try using the pseudocode: **https://www.palantir.com/docs/foundry/pipeline-builder/transforms-transform-data/#pseudocode-rendering**

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-15T18:09:56.820Z updated=2025-04-15T18:09:56.820Z -->

> https://www.palantir.com/docs/foundry/pipeline-builder/transforms-transform-data/#pseudocode-rendering

Thanks for these resources! Both could be useful, but is there a backend api that can retrieve these for a specified RID programmatically?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-15T20:33:47.959Z updated=2025-04-15T20:33:47.959Z -->

Just curious what is your usecase here? We have an endpoint that gets you the sandbox of your pipeline (I think this is what you’re referring to when you say large json output with a lot of metadata) but it’s not first class solution: `/pipelines-v2/get-sandboxes-with-snapshots`
