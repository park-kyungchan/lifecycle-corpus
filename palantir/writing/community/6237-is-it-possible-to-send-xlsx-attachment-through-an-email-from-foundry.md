---
title: "Is it possible to send XLSX attachment through an email from Foundry?"
source_url: "https://community.palantir.com/t/6237"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-03-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "06b96c51c9d944d45e9f698f07211faca82c26a02176c72ba94fdc06ec53a78a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Is it possible to send XLSX attachment through an email from Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-03-23T17:49:21.525Z updated=2026-03-23T17:49:21.525Z -->

I have a pipeline that generates excels documents. I want those to be attached and sent via email (notifications) from Foundry.

Is there a built-in way to do this ?

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-07-01T12:45:16.017Z updated=2026-07-01T12:45:16.017Z -->

Here is a detailed view of how to set it up:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/66f9f5b7263a12dc0e6f395d2d7d15b136bfef81_2_690x382.png)image2872×1594 262 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/66f9f5b7263a12dc0e6f395d2d7d15b136bfef81.png)

In short, you need to create an object with an attachment/media property, which can be populated manually or programatically. Once the object is created, you can use Automate to send notification, with the attachment of the object becoming an attachment to the notification.

Workshop with the action form to create object with attachment/media:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4d051a59753f912b1cf425d3fcb87f098022574f_2_690x278.png)image2246×908 135 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4d051a59753f912b1cf425d3fcb87f098022574f.png)

Example configuration of automate:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/2b016ca4ba345bf757ed591270fe4eb5439b25b1_2_518x500.png)image1320×1272 54.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2b016ca4ba345bf757ed591270fe4eb5439b25b1.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0e5297d324300d97bc5e30992c1fa38798112ec9_2_457x500.png)image1460×1596 297 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0e5297d324300d97bc5e30992c1fa38798112ec9.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fab3349a33c0e74933754a711b1553a4fb6090a9_2_386x499.png)image1430×1852 211 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fab3349a33c0e74933754a711b1553a4fb6090a9.png)

Email received

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8ff28b68970a1ae73e7894c0ae0d655bfabefdcc_2_690x437.png)image1392×882 48.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8ff28b68970a1ae73e7894c0ae0d655bfabefdcc.png)
