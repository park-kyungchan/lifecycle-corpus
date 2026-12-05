---
title: "What is the best way to create a fake stream for a POC?"
source_url: "https://community.palantir.com/t/4566"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d0617c3adda42fbae80dfe154f3b4194d3174d70cb5ad474f80619d888acecfb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What is the best way to create a fake stream for a POC?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-23T05:24:36.387Z updated=2025-07-23T05:24:36.387Z -->

Hello!

I am testing out a proof of concept (POC) with foundry and I would love to have a new mock request come in every 30 seconds. Since this is a POC, I don’t think there’s a need to go through the hassle of actually setting up a streaming service.

Ideally, every 30 seconds, the final workshop app can continuously update and show the new requests as they come in. In other words, I want a continuous way to add to and update my object set every 30 seconds.

I’m a little lost of what Foundry tools or configurations can be used to do this most effectively.

Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-24T09:27:52.925Z updated=2025-07-24T09:27:52.925Z -->

Using [https://www.palantir.com/docs/foundry/data-connection/push-based-ingestion](https://www.palantir.com/docs/foundry/data-connection/push-based-ingestion) with a Python script running on your laptop is what most folks do!
