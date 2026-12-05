---
title: "Can I create objects with increasing integer as primary key?"
source_url: "https://community.palantir.com/t/2140"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "28b2679e4b05a53f26556cd1f4a10be9e363a683d70a38700d0ca3b76e29b83c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# Can I create objects with increasing integer as primary key?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-09T18:42:33.016Z updated=2024-12-09T18:42:33.016Z -->

I want to create object with a primary key that will be a forever increasing integer.

Is it possible ?

How can I do this ?

Is this resilient to multiple “create” Actions called in parallel ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-10T03:57:03.706Z updated=2024-12-10T03:57:03.706Z -->

One way you could do this is have a separate id object that just keeps track of the latest numerical value and each time you create a new object A, you look at the ID object to get the primary key value (and increment as necessary)

I wouldn’t recommend this over using a hash as [user] mentioned above since it’s harder to maintain

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-12-10T12:04:00.356Z updated=2024-12-10T12:04:00.356Z -->

Totally agree. The recommended approach is to use unique UUIDs, or timestamp or a hash of the above.

In some situation, users might *really* want to have a forever increasing integer. I don’t advise for this nor I believe this is a good solution, but I wanted to check if there are technical solution without weighting the “should it be built”. ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-10T15:01:15.117Z updated=2024-12-10T15:01:15.117Z -->

The helper object solution is probably the most robust one, but it could increase the number of conflicting actions depending on how frequently they are run.

Relying on the current timestamp could also be an option if you don’t require consecutive integers. Via a function you could convert timestamps to epoch timestamps and write them into the integer property (though that could be vulnerable to clock skew).
