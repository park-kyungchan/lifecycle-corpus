---
title: "How can I create a Flutter hosted app which can bidirectionally communicate with Workshop?"
source_url: "https://community.palantir.com/t/3318"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8ea6b621c2ec110553ec29174b9f59bbba0fed6be614c7512b09997073153efe"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I create a Flutter hosted app which can bidirectionally communicate with Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-27T14:09:06.695Z updated=2025-03-27T14:09:06.695Z -->

I want to create an hosted app in foundry with only a frontend asset to upload in Developer Console.

I can create this in Flutter, and this should work.

However, if I want to iframe this application in Workshop, how can I expose the right API/events  to use it as a customer widget in Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-27T14:39:07.209Z updated=2025-03-27T14:39:07.209Z -->

The only way you can currently bidirectionally communicate with Workshop is [documented in the iframe docs](https://www.palantir.com/docs/foundry/workshop/widgets-iframe#step-1-modify-your-custom-application-to-communicate-with-workshop), specifically the `useWorkshopContext` hook provided by the [workshop-iframe-custom-widget npm package](https://www.npmjs.com/package/@osdk/workshop-iframe-custom-widget).

In your Flutter app you would need to be able to use this react hook as this is how you declare the interface of values expected and how you get the values passed from Workshop along with callbacks to update those values.
