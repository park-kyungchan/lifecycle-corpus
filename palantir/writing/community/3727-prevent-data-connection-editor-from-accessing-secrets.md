---
title: "Prevent Data Connection editor from accessing secrets"
source_url: "https://community.palantir.com/t/3727"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "19f7617ae3d9a1301f15a782b0c554d11783f7ca7b50a6ad987d11ce451ec610"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Prevent Data Connection editor from accessing secrets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-29T23:53:22.886Z updated=2025-04-29T23:53:22.886Z -->

Is there a way to let someone add syncs to a Data Connection source **without** giving them read access to all the source secrets?

Specifically, it seems like Data Connection won’t let me copy and paste source secrets out of the source directly, but I can turn on code import and then pull the secrets out in a code repo.

Asking because I’d like to let power users add new syncs to a Data Connection source without letting them access the (unfortunately extremely powerful) API key we’re using.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-29T23:54:45.309Z updated=2025-04-29T23:54:45.309Z -->

I think you’d just grant users edit permissions to the source, but not owner, and make sure code imports are disabled for that source.

`magritte:source-imports:manage-source-usage-restrictions` is the operation that controls whether or not a source can be imported into code, and that is granted only to the owner role by default. Editor should be sufficient to set up a sync via the point and click UI.

(credit to @user for this answer)
