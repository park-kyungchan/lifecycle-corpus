---
title: "Webhook from function"
source_url: "https://community.palantir.com/t/2003"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a43d54ccaa1f2239ec338cfb677e74dd716964e30a1c09619497b837ef625a1a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Webhook from function

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-25T14:19:52.856Z updated=2024-11-25T14:19:52.856Z -->

I’m triggering a webhook from a function by following the docs.

https://www.palantir.com/docs/foundry/data-connection/webhooks-reference/

However, how can I access the result (outputs) of the web-hook from my function once call ?

For example, if I’m parsing the whole JSON response in my webhook, how can I access this json from function ?

```
const response = source.myWebhook(....)
# response.json ? response.data ? ...

```
