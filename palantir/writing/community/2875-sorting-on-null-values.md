---
title: "Sorting on null values"
source_url: "https://community.palantir.com/t/2875"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "df72fdcad5df000d44043f68d60d788b4366b4299a9bcfdee11b21c72b7ba451"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Sorting on null values

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-13T10:24:54.919Z updated=2025-02-13T10:24:54.919Z -->

I have a function-backed column in an object table that returns a numeric value. When I sort on this column in descending order, the null values are treated as higher than the non-null values. This is a bit counterintuitive.

Seems like SQL Server treats null values as the lowest values, and Postgres may treat them as the highest values but provides for a NULLS FIRST or NULLS LAST optionality. In most use cases I can think of though, I’d want the null values at the bottom if I sort in descending order.

Is there a way to achieve this sorting (desc, nulls last) on an object table?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-14T21:00:00.922Z updated=2025-02-14T21:00:00.922Z -->

Hi @user,

Thanks for posting! Currently, there is not a way to override the default sorting behavior for function-backed columns, but we will track this as an open feature request.

As a viable but non-ideal workaround, you could considering also returning a separate “Sort Order” column from your function, as this would give you complete control over how to sort nulls or any value within your primary function-backed column.

Paul
