---
title: "Why can't I use allowMissingColumnsbool on unionByName"
source_url: "https://community.palantir.com/t/3386"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6c32cb5ad9fae3a35149a41d21e967420198924820a6aa86cffd4a422db1abfc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Why can't I use allowMissingColumnsbool on unionByName

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-03T08:37:35.054Z updated=2025-04-03T08:37:51.286Z -->

I’m trying to use this code:

`final_df = first_df.unionByName(second_df, allowMissingColumnsbool=True)`

per [https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.unionByName.html](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.unionByName.html)

Why do I get this error ?

`transforms.external.systems._redact_credentials_in_output.TypeError: DataFrame.unionByName() got an unexpected keyword argument 'allowMissingColumnsbool'   `

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-04-03T09:58:01.230Z updated=2025-04-03T09:58:01.230Z -->

Totally correct. Inattention mistake.

For some time it wasn’t available until spark upgraded, but indeed that’s not the issue here ! Thanks for the spotting !
