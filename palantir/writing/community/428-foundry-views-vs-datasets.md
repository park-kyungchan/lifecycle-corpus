---
title: "Foundry Views vs Datasets"
source_url: "https://community.palantir.com/t/428"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "363cc30f5ed14011ef55169780e4eec79171753e626afb939df186902987a862"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Foundry Views vs Datasets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-13T08:09:53.301Z updated=2024-06-13T08:09:53.301Z -->

Hi all,

We are wondering **whether there are fundamental differences between Foundry Views and regular datasets** in Foundry in terms of capabilities, i.e. can a View be used everywhere a dataset can be used (e.g. as input to a transform, to export to external systems etc.)?

In our use case, we would like to rely on the concept of Foundry Views to avoid data duplication and unnecessary identity transform computation between different projects. We are trying to assess whether we could accidentally corner ourselves into a problematic situation later down the line with this.

Thanks for your help!

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-13T09:43:58.325Z updated=2024-06-13T09:43:58.325Z -->

A View dataset can be used in any downstream application like a regular dataset.

A View is a Foundry dataset that does not hold any files containing data, but returns the union of the backing datasets when it is read. View datasets build like regular foundry builds, but complete almost instantly since no data is actually read or written as part of the build.

There are a few possible use cases for using Views:

- Folder organization - Replicate a dataset in a different location, but without wasting compute and storage.

- Updating the input datasets to a union dataset without the need to modify code.

- Creating virtual datasets, such that the backing datasets can be changed in the background without disrupting existing analyses or pipelines.
