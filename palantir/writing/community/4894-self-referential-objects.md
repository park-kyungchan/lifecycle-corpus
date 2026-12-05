---
title: "Self Referential Objects"
source_url: "https://community.palantir.com/t/4894"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6c3be80ab1cc895f4f1d960938d1cbcd952c95318ae29cd965d7fec6a8b1c3a0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Self Referential Objects

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-28T18:54:14.067Z updated=2025-08-28T18:54:14.067Z -->

Anyone have thoughts on self referential linking / hierarchies for objects? ex: object 1 → object 2 → object 2 → object 3

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-28T19:55:26.061Z updated=2025-08-28T19:55:26.061Z -->

This pattern is commonly implemented. The key is to maintain a clear naming convention for links, ensuring you always understand what type of relationship you’re traversing.

For example, if you have an **Employee** object with a property `manager_id`, you could create a one-to-many link from **Employee** to **Employee** (assuming employees have only one manager) to establish that relationship.

- On the `“one”` side of the link, you would name it some variation of `Employee Manager` with a similar API name. For instance: each `Employee` has one `Employee Manager`.

- On the `“many”` side of the link, you would name it some variation of `Direct Report Employee` with a similar API name. For instance: each `Employee Manager` has many `Direct Report Employee`(s).

This distinction is important when writing functions or performing any kind of link traversal query. It allows you to know which side of the relationship you’re targeting. For a given **Employee**, you can search around for their manager or search for their direct reports, and the objects that would be returned would be of type **Employee**.
