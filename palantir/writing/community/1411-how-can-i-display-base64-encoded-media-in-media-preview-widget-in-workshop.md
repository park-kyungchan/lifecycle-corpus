---
title: "How can I display base64 encoded media in Media Preview widget in Workshop?"
source_url: "https://community.palantir.com/t/1411"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "826333c18d5cd45eae8b61d19434785576821641e14bb0c5d0a45e3a83b9a8ef"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I display base64 encoded media in Media Preview widget in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-01T14:06:48.924Z updated=2024-10-01T14:06:48.924Z -->

I would like to display a b64 encoded icon stored in an object on a Workshop app.

I see the option of “base64-encoded string” in Media Preview in Workshop, how can I use it ?

![image](https://canada1.discourse-cdn.com/palantir/original/2X/0/0810531984c362ff32d45b8a4fee3119ba8e6739.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-01T14:09:55.053Z updated=2024-10-01T14:09:55.053Z -->

You can set the configuration of the Media Preview widget to “Media URL” and provide a string which is a data URI, like:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c728956e14acc18afcd3022fb4370317068a408b_2_690x224.png)image1163×378 63.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c728956e14acc18afcd3022fb4370317068a408b.png)

You can see some live example of this in the “Workshop design hub” that you can install from Marketplace in your Foundry enrollment.

Steps:

- Go in “Marketplace” application in Foundry

- Search “Workshop design hub”

- Click on the product and install it

- Look at the live example !

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b47aca97b1e6802bd6de4eeca2403ed6cb9a9aa1_2_690x362.jpeg)image1251×657 141 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b47aca97b1e6802bd6de4eeca2403ed6cb9a9aa1.jpeg)
