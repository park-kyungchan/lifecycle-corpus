---
title: "How to effectively preview PB transformations on large datasets?"
source_url: "https://community.palantir.com/t/1727"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8faa202c18f90f1197156841a41c2803b93b37402459351748e246e549d5811a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# How to effectively preview PB transformations on large datasets?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-01T16:41:19.018Z updated=2024-11-01T16:41:19.018Z -->

I have 6 relatively large datasets (5 smaller, 100-400GB, and 1 bigger, 2.6TB). In total they have ~50B rows. I do several steps of cleaning and filtering, by which the dataset is ~20B rows, before I do aggregations. I’d like to dive deeper in my aggregations and use preview. However, even when I sample the dataset my preview breaks or it takes unreasonably long. I tired both capping to 500 rows per dataset and sampling 0.02% of each of them, in both cases I have the same issue.

Is there an alternative to me just creating a separate pipeline to sample my datasets, test the pipeline and swap out the inputs later when I want to run the full build?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-01T17:53:41.604Z updated=2024-11-01T17:53:41.604Z -->

Hey @user when you say you tried capping to 500 rows, do you actually filter out the dataset to only 500 rows (like as a first transform) and then work from there? Or you’re just using the preview sampling strategies

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-01T18:05:28.691Z updated=2024-11-01T18:05:28.691Z -->

I limited in the preview 500 rows.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-01T18:11:55.114Z updated=2024-11-01T18:11:55.114Z -->

How large are your rows? Are there any string values that are super long or do you have 100s of columns?

You could try filtering at the beginning of your pipeline to take the row counts down or try an even smaller sampling strategy as a start

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-01T18:14:54.792Z updated=2024-11-01T18:14:54.792Z -->

Rearranging some filters and adding another null-check/filter did help. And now the preview computes in 30-60 seconds. However, if I’d to assume that the input was only 500 rows from each of the datasets, these additional filters shouldn’t in essence make a difference given how small the data should be expected at input.
