---
title: "Syncing GitHub code over to Foundry"
source_url: "https://community.palantir.com/t/4496"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ce3e7834ab365db0eb237d0ad8e807fa71b7c9bacc5b38bdb58650eb7c9cf23a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Syncing GitHub code over to Foundry

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-15T09:57:15.304Z updated=2025-07-15T09:57:15.304Z -->

Hi all, is it currently possible to connect to a private enterprise GitHub, and sync some python files over to a code repository in Foundry?

Noticed that the GH connector only supports agent worker connectivity (direct connection is out of the question because it’s not publicly accessible), but agent worker connections cannot be imported into a Code Repository, only agent proxy connections (which are only supported for REST API connections?)

Do let me know if there’s an easier way to do this and there’s something I’m missing, thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-07-15T10:36:06.734Z updated=2025-07-15T10:36:06.734Z -->

The goal here would be to use the code in foundry transforms - e.g. best case scenario would be the ability to connect to a remote repository and do something like ‘from X import Y’ in the code repositories python transform file
