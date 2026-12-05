---
title: "How do I perform an aggregation in Functions over an entire object set? ie with no groupby property"
source_url: "https://community.palantir.com/t/1562"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0331e9748ef3b4a9bfdbaccdb6a0c46371b7756f08bab0e7c69f1be5ba334132"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# How do I perform an aggregation in Functions over an entire object set? ie with no groupby property

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-17T03:45:15.162Z updated=2024-10-17T03:45:15.162Z -->

I want to compute the max of a column over an entire object set, without grouping by a property.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-17T05:02:51.244Z updated=2024-10-17T05:02:51.244Z -->

Hey @user ,

You could do: `Objects.search().employee().max(e => e.tenure);`

You can find more examples at the bottom of this page - [https://www.palantir.com/docs/foundry/functions/api-object-sets/#computing-aggregations](https://www.palantir.com/docs/foundry/functions/api-object-sets/#computing-aggregations)
