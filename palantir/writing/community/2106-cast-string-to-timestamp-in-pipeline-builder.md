---
title: "Cast string to timestamp in pipeline builder"
source_url: "https://community.palantir.com/t/2106"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "175df7febb84efd275d75c8045c4ff4354c3a4ecdcd9995326960e62f57edf2e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Cast string to timestamp in pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-05T17:45:40.834Z updated=2024-12-05T17:45:40.834Z -->

I have a string in the format of “Friday, March 29, 2024 2:44:57 PM” and I am trying to convert it to a timestamp in pipeline builder and it just does not work. any ideas?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-05T19:22:21.064Z updated=2024-12-05T19:22:21.064Z -->

Hey! What are the date formats that you have tried? Did you try

```
E, MMMM dd, yyyy h:mm:ss a

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-05T19:25:04.181Z updated=2024-12-05T19:25:04.181Z -->

If that’s giving you trouble, try parsing out the day of the week and use MMMM dd, yyyy h:mm:ss a instead. This should turn something like March 29, 2024 2:44:57 PM into a timestamp of 2024-03-29T14:44:57.000Z
