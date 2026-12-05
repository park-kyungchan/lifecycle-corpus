---
title: "How can I pass an object from workshop to an embedded iFrame?"
source_url: "https://community.palantir.com/t/1358"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "43f653726274dace298b051770938458a57efe1fe4e87d9fe2c829f9cae5385f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I pass an object from workshop to an embedded iFrame?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-24T14:56:44.902Z updated=2024-09-24T14:56:44.902Z -->

I created a button with an interaction to download an Excel sheet in Slate (the excel sheet is an object attachment). I want to integrate my button to a workshop and pass in the right object to my iFrame.

How would I go about passing an object to my iFrame?

[![Screenshot 2024-09-24 at 10.43.58 AM](https://canada1.discourse-cdn.com/palantir/original/2X/c/c8f94aab247e99d0c483e6ddab5f0d4083b57f4d.png)Screenshot 2024-09-24 at 10.43.58 AM744×222 19 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c8f94aab247e99d0c483e6ddab5f0d4083b57f4d.png)

[![Screenshot 2024-09-24 at 10.43.44 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f52c4d798fbdbc5ce926eced0c42542912cb41a7_2_690x150.png)Screenshot 2024-09-24 at 10.43.44 AM1126×245 26.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f52c4d798fbdbc5ce926eced0c42542912cb41a7.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-24T15:05:32.652Z updated=2024-09-24T15:05:32.652Z -->

You can pass parameters from Workshop to Slate in two ways:

1. Use URL parameters appended to the Slate URL - https://www.palantir.com/docs/foundry/workshop/widgets-iframe/#url-parameters

2. Use input parameters configured in the Workshop Iframe widget. These can be retrieved in your Slate app by using the `Slate.getMessage` event in the [Events panel] - https://www.palantir.com/docs/foundry/workshop/widgets-iframe/#input-parameters
