---
title: "Slate Calendar Widget Event Colouring"
source_url: "https://community.palantir.com/t/288"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c683f7165e5ab96ec22976af487742ca7be153654351e25ef5d20218eb0f4df6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Slate Calendar Widget Event Colouring

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-30T18:29:10.064Z updated=2024-05-30T18:29:10.064Z -->

In the Slate Calendar widget is it possible to colour events by some property value or is the colour shown just the colour of the object type?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T09:21:14.496Z updated=2024-05-31T09:21:14.496Z -->

Hello,

Slate Calendar widget events can be styled by grouping them in Series (see the `eventSeries` property in https://www.palantir.com/docs/foundry/slate/widgets-time/#calendar-widget). Each event HTML element will get a class named after its Series. This class can be used to apply styles using the Styles panel.

[![Screenshot 2024-05-31 at 10.15.33 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/9410b5e7c29e6ab4c986fc89ba2d84ad81cdf936_2_690x374.png)Screenshot 2024-05-31 at 10.15.33 AM3348×1816 443 KB](https://canada1.discourse-cdn.com/palantir/original/1X/9410b5e7c29e6ab4c986fc89ba2d84ad81cdf936.png)

You can use handlebars to set the Series to a list of property values, e.g. `{{myPropertyValues}}`.
