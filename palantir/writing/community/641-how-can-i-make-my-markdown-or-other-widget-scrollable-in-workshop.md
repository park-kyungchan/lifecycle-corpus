---
title: "How can I make my markdown (or other widget) scrollable in Workshop?"
source_url: "https://community.palantir.com/t/641"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1ea784ded7b9ed8a78cfa842fc8d4d85019ded32a84b28dc2fdb097ea1f4d5a3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I make my markdown (or other widget) scrollable in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-08T07:14:29.534Z updated=2024-07-08T07:14:29.534Z -->

I have a very long text I want to show in a small area on my application.

I want to make it scrollable so that users can see the whole text.

How can I make a markdown or another long widget scrollable in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-08T07:17:53.665Z updated=2024-07-08T14:35:21.059Z -->

We will have 2 elements : the parent section which contains the child widget (that will be scrollable):

![image](https://canada1.discourse-cdn.com/palantir/original/1X/cabfad94e27962bd68a8e7cdd799a149f89efd98.png)

You need to enable scrolling on the parent section:

![image](https://canada1.discourse-cdn.com/palantir/original/1X/46e0b7a2c106fe280b6b3f76b6241ae490b86f87.png)

The parent section will need to be have the ` Flex` configuration

![image](https://canada1.discourse-cdn.com/palantir/original/1X/03e9463a1955855564f619bd964586786d783a8c.png)

The child widget will need to have the `Auto(max)` configuration

![image](https://canada1.discourse-cdn.com/palantir/original/1X/6c50b293230ab11628b2d6ef0e599307d98e10bf.png)

The final result:

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/d4d7f732d18677cf427537a4012a6ac65c5fc059.png)image710×311 16 KB](https://canada1.discourse-cdn.com/palantir/original/1X/d4d7f732d18677cf427537a4012a6ac65c5fc059.png)

Note: If the text is cut at the end, you will need to increase the “max” size in the `Auto(max)` configuration of the markdown widget.

![image](https://canada1.discourse-cdn.com/palantir/original/1X/2c389d66472e84fb78e9a62eaf11a065c50806e2.png)
