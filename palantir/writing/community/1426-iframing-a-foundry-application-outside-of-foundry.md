---
title: "Iframing a Foundry application outside of Foundry?"
source_url: "https://community.palantir.com/t/1426"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9ded156ddf2fb2b9e15d137c7f0c7bad40613ad3e287cff03f1f89e46078580d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Iframing a Foundry application outside of Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-02T06:57:47.881Z updated=2024-10-02T06:57:47.881Z -->

I have an application built via Workshop in Foundry. I want to embed this application via an iframe in some of my corporate application.

Is it possible to iframe a Foundry application outside of Foundry ? What needs to be configured if anything ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-02T09:09:02.581Z updated=2024-10-02T09:09:50.459Z -->

It is definitely possible, you can find the relevant documentation here: [https://www.palantir.com/docs/foundry/administration/embed-foundry-externally](https://www.palantir.com/docs/foundry/administration/embed-foundry-externally).

Additionally, adding `?embedded=true` at the end of your workshop url will allow you to hide the Workspace sidebar.

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-05-05T07:59:38.325Z updated=2025-05-05T07:59:38.325Z -->

In case you develop locally, you can add “http://localhost:8080/” for example

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/673a21c99dcb6f5373b496b2fd8dcfb7e2b2a4b4.png)image667×500 39.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/673a21c99dcb6f5373b496b2fd8dcfb7e2b2a4b4.png)
