---
title: "Outbound Application without manual authorization"
source_url: "https://community.palantir.com/t/4256"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8505bd9a455d79fcdc6e56fd3ec95861e94f83d4581d3fa7c7232b47e072319b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Outbound Application without manual authorization

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-19T12:15:18.988Z updated=2025-06-19T12:15:18.988Z -->

If I want to use OAuth to authenticate with an external system within a webhook (or otherwise), broadly I have 2 options. I can either:

- run 2 API calls in the webhook, one to the OAuth endpoint get the token, and the other to run the call I care about

- set up an outbound application in Foundry which manages my Oauth for me

I would ideally like to use the second option here as it’s a much better abstraction and means I don’t really have to think about the OAuth call. However, if I use Outbound applications, it forces the user to click something, and then authenticate at a special endpoint (“Authorization Page URL”) before running the webhook. Is there anyway I can bypass all this as it’s not necessary and disrupts the user workflow.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-19T12:55:25.180Z updated=2025-06-19T12:55:25.180Z -->

Doing a bit more digging - I think I’m asking the wrong question. The question I mean to be asking is whether outbound applications will ever support Client Credential Grants instead of just Authorization Code Grants
