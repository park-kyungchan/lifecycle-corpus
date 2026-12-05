---
title: "Anyone figure out a way to make a “select all” button in a workshop for a object list?"
source_url: "https://community.palantir.com/t/4896"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8cd6fa7ccb7c13d90a72d01513cc11ea793f38f5b83a9a92cbc59371e6cbcf79"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Anyone figure out a way to make a “select all” button in a workshop for a object list?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-28T21:42:25.441Z updated=2025-08-28T21:42:25.441Z -->

Anyone figure out a way to make a “select all” button in a workshop for a object list?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-28T21:58:27.553Z updated=2025-08-28T21:59:11.812Z -->

You can make a Select All button by creating a button, then having the button event set the selected object set for the object list equal the entire object set for the object list. For example:

**Object List Configuration:**

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3e4aec7a318f3c614d561ceba787d2d77ad7df0.png)image686×314 12 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3e4aec7a318f3c614d561ceba787d2d77ad7df0.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/aaf70547561fadfef320ddb4f5877fb49c1b7db7_2_322x375.png)image676×786 42.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/aaf70547561fadfef320ddb4f5877fb49c1b7db7.png)

**Button Configuration:**

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0cc8ee503ebc78371c56f6920a0eac64ea4e4db0_2_386x499.png)image672×870 41.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0cc8ee503ebc78371c56f6920a0eac64ea4e4db0.png)

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-08-29T00:06:56.853Z updated=2025-08-29T00:06:56.853Z -->

If you enable multi-select and show the object list header, there will be a select all check mark that will allow you to select the entire object list.
