---
title: "Conditionally Setting Default Values in Foundry Action Forms"
source_url: "https://community.palantir.com/t/541"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f160396cce4e038dfb7fbeac7527aa2933d7567eb6663e82b9c6788702fcdb23"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Conditionally Setting Default Values in Foundry Action Forms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-26T23:29:10.043Z updated=2024-06-26T23:29:10.043Z -->

Is it possible to conditionally set a default value for a field based on the value of another field in the form? Specifically, I have a createObject Action form where a user can optionally select an object reference from a dropdown. If they select an object, I’d like a different field to default to a property from the selected object. If they don’t select an optional object, I would like that separate field to default to a static value. eg. If fieldA is selected, default fieldB to fieldA.propertyVal. If fieldA is left blank, default fieldB to 0. The `Default Value` section of the Action parameter only allows you to select one of those options but not both.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-26T23:29:54.435Z updated=2024-06-26T23:29:54.435Z -->

Yes this is possible! You can use an override condition to pull the default value using the optional Object Reference when present and then rely on a standard, static default otherwise.

[![image (3)](https://canada1.discourse-cdn.com/palantir/optimized/1X/f28cf6b1f5ad7f5375916789963963e2b314d22d_2_525x500.png)image (3)903×860 34.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/f28cf6b1f5ad7f5375916789963963e2b314d22d.png)

[![image (4)](https://canada1.discourse-cdn.com/palantir/optimized/1X/0d1376f4721a3a230c32d0e3847cc2285fd1300f_2_466x500.png)image (4)949×1018 41.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0d1376f4721a3a230c32d0e3847cc2285fd1300f.png)
