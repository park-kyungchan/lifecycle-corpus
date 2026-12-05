---
title: "How can I get the property of a struct in Contour?"
source_url: "https://community.palantir.com/t/394"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "12dd9e7f6aaf1c7664b76d5fba2217deaeedb20e376d2bfc26d08719bcded1dc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I get the property of a struct in Contour?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-07T21:42:56.319Z updated=2024-06-07T21:42:56.319Z -->

I have a column in my dataset that is a highly nested struct. I want to get one of the properties of that struct in my contour analysis, but I can’t find any expressions related to manipulating structs.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-07T22:06:54.121Z updated=2024-06-07T22:06:54.121Z -->

Hi @user,

Unfortunately this isn’t possible in Contour, which supports only `String`, `Integer`, `Double`, `Boolean`, and `Date` types in expressions.

You could, however, convert your analysis into a Pipeline Builder pipeline which has strong support for `Struct`!  You can find an option to do this automatically at the end of your Contour path.  You can then use the output of this pipeline to form the basis of your analysis instead.
