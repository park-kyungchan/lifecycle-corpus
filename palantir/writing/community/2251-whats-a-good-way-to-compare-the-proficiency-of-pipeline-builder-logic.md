---
title: "Whats a good way to compare the proficiency of pipeline builder logic?"
source_url: "https://community.palantir.com/t/2251"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7b117398583bb72fad7d17504bd449f9079fca68ca5683e554e3057fce208972"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Whats a good way to compare the proficiency of pipeline builder logic?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-17T17:29:44.494Z updated=2024-12-17T17:29:44.494Z -->

Im working on a pipeline that involves an aggregation and a UDF. Im curious in which order they’re most proficient, curious how someone would test that. Is it better to aggregate first so there’s fewer rows through the UDF, or UDF first so there’s fewer resultant aggregations.

One idea that comes to mind would be to translate it to a Juypter notebook and do more traditional benchmarking where the time to compute the two patterns in measured and compared. Just curious if there’s a best practice that people are using with success.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-17T20:40:35.765Z updated=2024-12-17T20:40:47.260Z -->

Hey! One thing to note is that UDFs run in a Jupyter notebook will not be the same architecturally as UDFs defined in the Foundry platform, so you can’t really expect to get accurate results with that test. Spark also optimizes your jobs, meaning that it might re-order your operations based on what it deems to be the most efficient.

The most accurate thing to do would be to create different branches in your pipeline, construct the two different approaches you want to test out, and deploy/build each branch on the same compute profile. You can compare their query plans to see if they’re actually doing the same thing under the hood. If not, you should then be able to compare execution times / other metrics shown in the build dashboard to see which path would be better suited for your use case.
