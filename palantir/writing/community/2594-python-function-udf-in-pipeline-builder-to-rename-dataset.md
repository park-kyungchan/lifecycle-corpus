---
title: "Python function UDF in Pipeline Builder to Rename Dataset"
source_url: "https://community.palantir.com/t/2594"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ef9c2663138022741de15e4ab4ca8ca98a905cf97b852cf67fca9ac7830bc44d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Python function UDF in Pipeline Builder to Rename Dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-21T16:30:51.495Z updated=2025-01-21T16:30:51.495Z -->

It is possible to have a python function UDF in pipeline builder rename columns? Instead of inputting columns and outputting columns, we would need to be able to input two datasets and the output would just be one of the dataset with all the columns renamed.

In the documentation for python UDFs in pipeline builder, the input and outputs both seemed to be columns.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-21T18:42:49.670Z updated=2025-01-21T18:42:49.670Z -->

Hello,

To my knowledge, this is currently not available. You can only define an output, but not the output column name with a Python function UDF.

However, you can specify the output column name when calling the UDF in Pipeline Builder.
