---
title: "Generating a heavily scoped token"
source_url: "https://community.palantir.com/t/3426"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "afcced875db64119c26b2828b0d0e9cd3de6e1ac77697adfd46dbfc81573eb1f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Generating a heavily scoped token

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-07T14:26:45.617Z updated=2025-04-07T14:26:45.617Z -->

I would like to create a token that is strictly scoped only to accessing a single resource (a dataset, with viewer permissions) in Foundry. Such token would be used to automate certain testing which relies on information from that dataset.

Is there a straightforward solution allowing me to do that?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-07T17:37:17.926Z updated=2025-04-07T17:37:17.926Z -->

Thanks @user ! How would I go about obtaining a TPA and do they need to be refreshed every 24h?

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-04-07T18:08:11.175Z updated=2025-04-07T18:08:11.175Z -->

Yup as @user mentioned you could make a third party app in dev console ([docs](https://www.palantir.com/docs/foundry/ontology-sdk/oauth-clients))  and then use the client_id and secret to call the [token endpoint](https://www.palantir.com/docs/foundry/platform-security-third-party/writing-oauth2-clients#token-endpoint).

You can grant that third party app only read access to the dataset, however, it is not currently possible to restrict what resources the TPA can be given access to upon creation of the client_id and secret
