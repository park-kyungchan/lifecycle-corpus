---
title: "Programatically get all sources / projects where a network egress policy is imported?"
source_url: "https://community.palantir.com/t/3841"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "09ca19fae5dfbb15667532585b23461f9bef042feac52964ca603d2b8febf25d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Programatically get all sources / projects where a network egress policy is imported?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-12T13:43:09.015Z updated=2025-05-12T14:02:49.726Z -->

For a given network egress policy, is there an API endpoint to get which sources or projects/repos/compute modules import it?

In Control Panel, one can see this information in the UI, but fed by GraphQL, so the endpoint cannot be replicated programatically.

[![network egress](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/003af5a3455cf1b5b6a513e1d45a24e9d34d82fe_2_689x283.png)network egress2536×1042 161 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/003af5a3455cf1b5b6a513e1d45a24e9d34d82fe.png)

For context, the requirement is to provide a comprehensive list of network egress the users do on the platform for audit/governance purposes, and the current idea is to get all network policies and then check where they are imported. We are aware that some egress might be happening without network egress policies but rather through Data Connection Agents, so for those we’d need a separate workflow.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-26T12:47:07.349Z updated=2025-05-26T12:47:07.349Z -->

Hi @user

As of today there are no public APIs available to retrieve this information programatically.

Barth
