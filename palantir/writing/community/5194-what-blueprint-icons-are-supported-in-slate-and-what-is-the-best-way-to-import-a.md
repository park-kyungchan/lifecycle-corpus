---
title: "What blueprint icons are supported in slate? And what is the best way to import any that are missing?"
source_url: "https://community.palantir.com/t/5194"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d7146bd62761e3b4001f076d10b4f5fccd973ebb57ce9127035c15b0a5327a0a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# What blueprint icons are supported in slate? And what is the best way to import any that are missing?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-06T13:51:02.859Z updated=2025-10-06T13:51:02.859Z -->

Hi,

I am trying to use a variety of icons on my slate page using the method described in the [slate docs](https://www.palantir.com/docs/foundry/slate/concepts-styles/#icons). However, I notice that many icons are not supported. Is there a list of what icons are supported, and how can I best import the icons that I need from the comprehensive list [here](https://blueprintjs.com/docs/#icons/icons-list)? Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-06T16:00:57.425Z updated=2025-10-06T16:00:57.425Z -->

How you reference Blueprint icons depends on which version of Blueprint you are trying to reference. As of this question, the docs are referencing Blueprint v1, which is why it may seem like the icons from v6 are not working as expected.

When referencing Blueprint icons, follow the instructions specified in the desired Blueprint version for [Icon CSS API](https://blueprintjs.com/docs/#core/components/icon.css-api) in order to access the icons for that version of Blueprint.

For example, in Blueprint v6, references would look like:

```
<span class="bp6-icon-standard bp6-icon-clean"></span>

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-10-06T16:31:58.282Z updated=2025-10-06T16:31:58.282Z -->

This makes sense! Just tested on my end to confirm that this worked. Thank you!
