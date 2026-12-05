---
title: "Checks don't trigger on my Code repository - Why?"
source_url: "https://community.palantir.com/t/1012"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "acf633fea4638a24c5395a3fbcc2f1dad5d6929414043eaff1eba92e65faa4a4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Checks don't trigger on my Code repository - Why?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-13T07:54:38.679Z updated=2024-08-13T07:54:38.679Z -->

I have a Code Repository where I’m creating branching, editing code and opening PRs to master. However, the PRs can’t be merged because of this error: “Some of the required checks have not started running yet: ci/foundry-publish”

Looking at the “checks” tab, there is no checks running since quite some time, and edits/commits on the code of that branch is not triggering new Checks.

Why ? How can I solve this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-08-13T07:56:34.188Z updated=2024-08-13T07:56:47.326Z -->

Someone might have disabled the “Code Checks Webhook” in the repository’s settings.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/9/9b2323e1452d969165c148afbb968aa863c19e77_2_690x228.png)image1080×358 21.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/9/9b2323e1452d969165c148afbb968aa863c19e77.png)

Navigate to the “Settings” tab, then the “Webhooks” tab and then verify that the “Code Checks Webhook” is enabled. This toggle is triggering Checks automatically, when one commits code. If disable, checks won’t trigger automatically.
