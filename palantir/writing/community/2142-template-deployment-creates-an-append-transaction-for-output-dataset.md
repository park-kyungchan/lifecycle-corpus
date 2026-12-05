---
title: "Template deployment creates an append transaction for output dataset"
source_url: "https://community.palantir.com/t/2142"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b7834389f442dc0acee20802ac6805303cf4f37e1d4286348aeba2f967defe16"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Template deployment creates an append transaction for output dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-09T20:53:53.094Z updated=2024-12-10T09:45:06.319Z -->

Hey team,

I know template is sunset but we are still using it in my team because the migration to marketplace is quite complex. I was wondering the conditions for a template deployment to create an append transaction for the output dataset of a transform? I can see in prod that the template deployment always create an append transaction with 0 bytes of data and some custom metadata

```
{
  "spark-catalog": {
    "master": {
      "partitionColumnNames": [],
      "bucketSpec": null,
      "partitions": []
    }
  }
}

```

When I try and replicate in a test environment, I only have an append transaction on first deployment, and I don’t get it on second deployment anymore even after changing the transform. Does anyone know why there is an append transaction in the first place and the conditions for a template deployment to trigger one?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-10T10:43:20.948Z updated=2024-12-10T10:43:20.948Z -->

Hi, just to clarify, is the issue that you expect on the second deployment, for the transform to build a second time and for there to be another append transaction or what is the expectation?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-10T10:56:31.573Z updated=2024-12-10T11:12:06.824Z -->

Hi Emily, the expectation is what I observe in production - anytime a template is deployed, an append transaction is created on the output datasets by template, regardless of whether or not you build the transform
