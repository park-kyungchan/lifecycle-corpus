---
title: "Data Connection Agent - Automatic Fingerprint Refresh"
source_url: "https://community.palantir.com/t/1911"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c8fa4dac2057d81b4457bcfd5cbd687f82418c134a9e3516948c5ff2f66be1c3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Data Connection Agent - Automatic Fingerprint Refresh

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-18T12:58:28.897Z updated=2024-11-18T12:58:28.897Z -->

If a data connection source is setup via an agent, and the source’s fingerprint  changes for whatever reason, I assume the syncs will just stop working, as the agent will not trust the source anymore?

However, if the old fingerprint is removed from `known_hosts` on the data connection agent’s host, would that be enough for the agent to make the connection, or is it required to manually SSH into the source system and approve the connection manually so that the new fingerprint gets saved? Some users have reported that the latter was the case for them, so I wanted to check if there are any guarantees/processes for Data Connection agents that account for these situations?
