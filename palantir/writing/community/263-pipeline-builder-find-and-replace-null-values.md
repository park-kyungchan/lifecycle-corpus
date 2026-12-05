---
title: "Pipeline Builder - find and replace null values"
source_url: "https://community.palantir.com/t/263"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "deeb67e5751be102a770829591b2e1928db79c1a6b9c153830baece2e1933451"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Pipeline Builder - find and replace null values

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-23T13:45:04.001Z updated=2024-05-23T13:45:04.001Z -->

Hi forum,

What is the best way, in Pipeline Builder, to replace null values in a column with a string. Regex replace can replace empty strings, but that seems to find and replace all instances of a single string

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-23T13:55:06.736Z updated=2024-05-23T13:55:06.736Z -->

You can replace null values with `coalesce`/`first non null value`.

https://www.palantir.com/docs/foundry/pb-functions-expression/firstNonNullV1/

You can do `coalesce(column("columnName"), "my_value_when_null")` for example.
