---
title: "Overwriting a host header in webhooks"
source_url: "https://community.palantir.com/t/5549"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a451e60edc0a69df21cb192b96cfbf8b120374b40d8903b454077abae1b902d6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Overwriting a host header in webhooks

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-11-26T02:55:01.895Z updated=2025-11-26T02:55:01.895Z -->

I’m trying to find a workaround for a webhook configuration where **modifying the host header is not allowed**.

**Context:**

I have a REST API datasource which is using an agent. I am trying to create a webhook which calls a POST endpoint using an IP address, but it requires the host header set to `HOST_XXX` (where XXX is a number). Since it is not allowed to modify the host header in the webhook configuration, I’m looking for alternative solutions.

**What I’ve Tried:**

I attempted the following workaround:

1. Added an entry to `/etc/hosts` on the agent machine:

```
   10.xxx.xxx.xx HOST_XXX

```

1. Changed the webhook to call `HOST_XXX` instead of the IP address directly

The idea was that by using the domain name, the host header would automatically be set correctly.

**The Problem:**

I’m getting an **“invalid domain”** error with this approach.

**Questions:**

1. 

Seems like this error is caused by the underscore in the domain name (`HOST_XXX`)? Would it be possible to allow the host with “_” if this is the right workaround?

2. 

What’s the recommended workaround when you can’t modify the host header in webhook configurations?

Any guidance would be appreciated!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-12-03T08:43:08.672Z updated=2025-12-03T08:43:08.672Z -->

The recommended solution here is to hit the api directly in the code repo using an agent proxy policies.
