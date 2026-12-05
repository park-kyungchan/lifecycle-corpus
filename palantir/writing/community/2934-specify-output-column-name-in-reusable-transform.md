---
title: "Specify output column name in reusable transform"
source_url: "https://community.palantir.com/t/2934"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "23caad3412dc44a53c0f6105f0792aae1841c7a41052375015f8181854b3eb54"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Specify output column name in reusable transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-18T21:19:41.203Z updated=2025-02-18T21:19:41.203Z -->

I have a sequence of steps that I want to apply to a few of my columns in my pipeline. I would like to make it re-usable, but both custom expressions and transforms do not give me what I want.

- Custom expression - I would need to nest each of my steps as inner calculations, and maintaining a 6+ nested expression sounds horrible.

- Custom transform - there is no way to specify the output column name of my transform.

Ideally I want to input my column, and have all of the steps run, and replace that same column with the new value.

Is there a good way to do this in PB today?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-19T14:47:18.041Z updated=2025-02-19T14:47:18.041Z -->

Hey @user, you’re correct about all that you described. Custom expressions and custom transforms as they are today don’t do what you’re looking for.

This ask has come up before though a few times so I will track internally with the team. Our future library editor could solve this, but there may be something simpler we can do before then.
