---
title: "Is there a way to create new columns from existing column values w/ PipelineBuilder transforms?"
source_url: "https://community.palantir.com/t/217"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "77666958633e999a65eed34d662f368094959d28cba6ff846711b2244e1d1adc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Is there a way to create new columns from existing column values w/ PipelineBuilder transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-10T15:40:23.405Z updated=2024-05-13T13:04:40.792Z -->

I would like to create new columns in a dataset (or a new dataset) based on existing column values. So if an existing column of interest has 3 unique values,  I would like to create 3 new columns who’s names correspond to the 3 unique values. The **new** columns’ values would then correspond to another existing column who’s value would be part of the same row.

In the example below (data is notional, from dev-stack), I would like to create new columns where the values in `p__type` would  be the new column names, and the corresponding `p_propertValue_...`  would be the column values.

So after transforming this dataset, ideally there would be new columns that look like:

- 

col_name: `com.palantir.property.Name` w/ values `oakley`, `elijah`, `baker`, and `aaa`

- 

col_name: `com.palantir.property.Language` w/ values `house`, `above`, `itself`

- 

etc.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/319d4617bb3ee42a94ac3037649b50c76893e9bf_2_690x330.png)image1458×698 93.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/319d4617bb3ee42a94ac3037649b50c76893e9bf.png)

I’m wondering if this is possible using built in PipelineBuilder transforms or if I’ll need to write a UDF / External Transform.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-10T17:08:59.970Z updated=2024-05-10T17:08:59.970Z -->

Hey @user try using the pivot board in Pipeline Builder! If you run into any trouble/confusion let us know

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-10T18:23:37.299Z updated=2024-05-10T18:23:37.299Z -->

thanks @user ! is there a way to avoid having to do any aggregations? I would just like to pivot the string values to the new column as values instead of applying an expression and having the result of the expression as the values ![:frowning:](https://emoji.discourse-cdn.com/apple/frowning.png?v=12)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-10T18:56:37.346Z updated=2024-05-10T18:56:37.346Z -->

Hey @user can you try “First” in the aggregation field? Or “collect array” and then explode the array after the aggregation
