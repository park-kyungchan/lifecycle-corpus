---
title: "Grouping multiple pipeline builder applications best practices"
source_url: "https://community.palantir.com/t/163"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8035ffdb5f5c61e0b4748e9a6d42ca3baf151c04825e30a64b08a07498be7801"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Grouping multiple pipeline builder applications best practices

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-26T14:22:37.322Z updated=2024-04-26T14:22:37.322Z -->

What are best practices for grouping multiple pipeline builder applications? We have about a dozen related pipelines in a given project and are currently just keeping them in a folder.

Is there a way similar to a code repository to have a single resource that helps group related pipeline builders in a single area/what are best practices beyond just keeping them all in a folder?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-30T16:26:07.429Z updated=2024-04-30T16:26:07.429Z -->

At the moment, we don’t have guidelines on how best to organize several interconnected pipelines. This is partially because organizational requirements vary, which may result in needing different projects for different pipeline stages. Additionally, some users may prefer to segment their pipelines by “pipeline stage” (raw/clean/transformed), whereas others may prefer to segment their pipelines by subject matter (airplanes, flights, etc).

As an alternative to a folder, you can save a Data Lineage graph that contains all the inputs and outputs from the pipelines in question. This won’t dynamically update as new datasets are added to the overall connected graph, but can provide a convenient way to zoom out and see the entire system end to end.
