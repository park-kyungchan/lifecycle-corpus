---
title: "Is there a way to tell if/where a python/typescript function is used in a workshop?"
source_url: "https://community.palantir.com/t/633"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e4de104b782a611c97b9b3a5eb1627f300fa467fa12eb1b0debe86d4683d58ab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Is there a way to tell if/where a python/typescript function is used in a workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-04T12:01:47.743Z updated=2024-07-04T12:01:47.743Z -->

Trying to find the usage of a function, for now I’m manually looking up variables, actions & widgets in workshops I believe are using it.

Is there a more automated way?

Goal here is to:

- see how the function is used in an actual app

- clean up unused code

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-04T15:21:16.383Z updated=2024-07-04T15:21:16.383Z -->

There is a section at the bottom of the Function overview in Ontology Manager that details the usage history of a given Function. That section generally will include the application that initially triggered the Function execution, for example Workshop.

Note that this is specifically usage **history**, so does not provide a concrete guarantee that there are no dependencies even if there’s no usage history.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-04T16:51:16.942Z updated=2024-07-04T16:51:16.942Z -->

If you need to take it one step further - you can also find out *where* each function is used and what version within a workshop by going to the left panel Overview → Functions.

[![Screenshot 2024-07-04 at 17.41.03](https://canada1.discourse-cdn.com/palantir/optimized/1X/08f5984f11c739616652628ecdba0b4655a0f0a7_2_295x500.png)Screenshot 2024-07-04 at 17.41.03494×836 52.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/08f5984f11c739616652628ecdba0b4655a0f0a7.png)

[![Screenshot 2024-07-04 at 17.40.26](https://canada1.discourse-cdn.com/palantir/optimized/1X/12faed1ada8efbd841a0917b2182eec1e6322f0c_2_338x500.png)Screenshot 2024-07-04 at 17.40.26644×950 60.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/12faed1ada8efbd841a0917b2182eec1e6322f0c.png)

Bonus: if you select a function you can bulk upload all instances to a specific version from here as well.
