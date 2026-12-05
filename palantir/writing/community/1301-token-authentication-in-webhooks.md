---
title: "Token Authentication in Webhooks"
source_url: "https://community.palantir.com/t/1301"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "269294959dfbea37c41022d5cd7adb94e59a986c873a49154f7c0a21d5f53ff7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Token Authentication in Webhooks

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-17T17:24:36.357Z updated=2024-09-17T17:24:36.357Z -->

Hi everyone!

I was wondering if there is any way to edit authentication bearer tokens in data connection webhooks in Foundry? I’m currently using a webhook but would like to have the ability to update the token when it expires.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-09-18T11:53:56.485Z updated=2024-09-18T11:53:56.485Z -->

Hey @user

Webhook authentication is pulled from the associated source. So, you can update the token in your source and it will automatically be used by the webhooks.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-19T03:03:01.570Z updated=2024-09-19T03:03:01.570Z -->

Note that you should generally be using service user [Client Credentials](https://www.palantir.com/docs/foundry/data-connection/webhooks-reference/#client-credentials-grant) instead of a regular user API token for this sort of thing, because that would ① avoid the need to update the token when it expires and ② be more compatible with general security best-practices.
