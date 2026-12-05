---
title: "Configure action with two sequential webhooks then function"
source_url: "https://community.palantir.com/t/3871"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "de75e7e74ee5e8bc15bc6738a4dcc5be355e85e71bdf9df01aba8bbcd6246520"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Configure action with two sequential webhooks then function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-14T18:56:55.895Z updated=2025-05-14T18:56:55.895Z -->

Is there a way for an action to run two webhooks then a function afterwards? Currently, if I add two webhooks then an function to a webhook, the function gets sandwiched between the webhooks.

I’m unable to chain the API calls in a single webhook due to other non-product limitations.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-15T14:30:05.325Z updated=2025-05-15T14:30:05.325Z -->

Action types only support setting up one synchronous (pre-function) webhook. However, with external functions (see https://www.palantir.com/docs/foundry/data-connection/external-functions/) it is now possible to call webhooks directly from within your function. You could call the webhook at the start of the function.
