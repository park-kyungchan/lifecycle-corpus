---
title: "OIDC Oauth authentication via Kafka"
source_url: "https://community.palantir.com/t/3244"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "965b43ecec980674a1a0ab508ab8f233923479d51aab7dbf31b575a96fbb0a00"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# OIDC Oauth authentication via Kafka

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-20T21:30:52.598Z updated=2025-03-20T21:30:52.598Z -->

Hi data-connection,

A user asked me to confirm if their connector supports Oauth authentication via OIDC. Based on the docs, I see that we do support OIDC. But, how would i confirm if the particular connector they’re using can support this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-25T11:49:18.352Z updated=2025-03-25T11:49:35.443Z -->

Hi @user,

We support OIDC for a few connection types listed in [our docs](https://www.palantir.com/docs/foundry/data-connection/oidc#supported-sources) , but not Kafka as of today.

Thanks

Barth
