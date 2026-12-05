---
title: "Retrieve the domain associated with a network egress policy"
source_url: "https://community.palantir.com/t/291"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "13d6e6c1f5ffd5acd84ad227daf1387444243831c04fad7afc7e026142748d82"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Retrieve the domain associated with a network egress policy

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T11:54:35.798Z updated=2024-05-31T11:54:35.798Z -->

Hey,

I have built a product in Marketplace that calls an external API for some processing, using External Transforms. I setup a network egress policy to make the external call possible, and that works fine.

The challenge is that the domain that the external API is hosted on isn’t static. Instead, I want it to be configured when deploying my Marketplace product.

Since the network egress policy is an input in Marketplace, I am already able to map the right domain when deploying my product. However, I could not find a way to retrieve the domain associated with the egress policy in my External Transforms code. Is this possible? Or is there an alternative to make the domain configurable in my product?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-01T11:27:06.322Z updated=2024-06-01T11:27:06.322Z -->

You’re right that all of this will be simplified once Marketplace supports source-based external transforms, but in the meantime this is a great workaround. Thanks!
