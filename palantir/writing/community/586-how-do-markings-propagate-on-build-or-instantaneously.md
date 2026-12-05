---
title: "How do markings propagate: On build or instantaneously?"
source_url: "https://community.palantir.com/t/586"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2ff1616f2c6604f00a6682557c7597beb473ca6dcf5905f854ad19f1919e921e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How do markings propagate: On build or instantaneously?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-01T10:51:09.114Z updated=2024-07-01T11:18:19.006Z -->

I have a pipeline, including datasources, datasets, restricted-views and then that backs Objects Types.

How are the markings propagating in this situation ? Are builds required for the markings to propagate ? Do they propagate immediately when applied ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-01T11:20:56.779Z updated=2024-07-01T11:20:56.779Z -->

If you apply a marking to a resource (either by applying it directly on the dataset or by applying it on a parent project/folder) then the resources that are downstream of that dataset in the pipeline will *immediately* have this marking propagated. This is because you’ve marked the data as sensitive and therefore all derived data is marked as well.

Similarly, if you are removing the marking from a resource where the marking is directly applied (or via a parent project/folder), then it will *immediately* be removed from downstream resources in the pipeline. (That is of course, unless these resources have the marking separately applied or propagated.)

You can simulate these effect as described in https://www.palantir.com/docs/foundry/data-lineage/see-impact-marking-changes/.

Now, if you are removing an *inherited* marking in a pipeline, then those effects are not immediate and require re-building downstream resources. This is because, unlike the case above, you’ve declared that the transformation is redacting the sensitive data in some way that makes the output not sensitive (e.g. removing a sensitive column). Thus, it requires running this transformation for the output to lose its marking.

Note that this can be complicated with incremental pipelines. Read more in https://www.palantir.com/docs/foundry/building-pipelines/remove-inherited-markings/.
