---
title: "Can I set up a REST API source that uses OAuth to authenticate for both syncs and external transforms?"
source_url: "https://community.palantir.com/t/3085"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "102460913b2c9f574ec3924231c7df8914e29f2265d8329725e99afd8d1dcd25"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Can I set up a REST API source that uses OAuth to authenticate for both syncs and external transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-06T15:31:35.844Z updated=2025-03-06T15:40:35.009Z -->

I’m setting up a pipeline that reads from and writes to an external system. That system uses OAuth for authentication and has given me a client id and secret.

Where we’ve done this before in the past, we’ve used the sunset legacy REST API source type and configured a separate auth call to extract the resulting token prior to the main call.

We also used the now-deprecated export tasks to write out to the external system.

This time around, I’d like to make sure that I’m only using supported platform features if possible (the new REST API v2 source type + external transforms). I have read some info in [the docs](https://www.palantir.com/docs/foundry/administration/configure-outbound-applications/) about using outbound applications for OAuth but it sounds like there has to be a popup shown to a user, who then approves the connection? That won’t work for us since the pipeline is fully automated rather than involving webhooks and specific user actions

Is there a way that I can make this work or do I need to copy the legacy setup again?
