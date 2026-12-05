---
title: "How to check if a filter is \"empty\" in Workshop?"
source_url: "https://community.palantir.com/t/2711"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "65f9956c805ff6922790b2c7292ca7187d9c34a8518b45884b774e17aa59d050"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 6 regular posts); usernames omitted."
---
# How to check if a filter is "empty" in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-01-30T13:28:07.116Z updated=2025-01-30T13:28:07.116Z -->

I want to check if a filter is “empty”, as in, the user did not select any criteria to filter on.

The reason is that I don’t want to show some part of the application until and unless the user has started to filter down the initial object set which is fairly large.

I don’t see a variable transformation that allows it.

How can I check if a filter is “empty” ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-01-30T14:11:39.396Z updated=2025-01-30T14:11:39.396Z -->

You could set a boolean for the count of objects <threshold or check that the filtered set is smaller than the unfiltered object set.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-01-30T14:58:53.167Z updated=2025-01-30T14:58:53.167Z -->

Agree. I think my intent was to avoid making count computation on the backend and instead “just” compare the filter with something else (e.g. another filter etc.)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-30T15:20:06.547Z updated=2025-01-30T16:34:57.173Z -->

This is a feature request for variable transforms that we are tracking internally.

As a potentially workaround, if you know what property users will be filtering on you could use [filter value extraction](https://www.palantir.com/docs/foundry/workshop/object-set-filter-variables#filter-value-extraction).  By setting up some default values backed by variables, you could check those variable values to ensure that they are not yet defined.

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-03-31T07:46:14.383Z updated=2025-03-31T07:46:14.383Z -->

Unfortunately, this is not available currently.
