---
title: "Navigate to different object view tab with button"
source_url: "https://community.palantir.com/t/1111"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "32115325ad74517384b96faa7c8110e7adee08ed12511c1a08e8e013024d3c56"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Navigate to different object view tab with button

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-22T07:54:43.287Z updated=2024-08-22T07:54:43.287Z -->

Hello,

I am configuring an object view for one of my object types, and it has multiple different tabs, each configured with a Workshop module.

I would like to create a button on the “Overview” tab that navigates to one of the other obejct view tabs. Is this possible? I can’t seem to find any button on-click events that correspond to this.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-22T13:55:50.334Z updated=2024-08-22T13:55:50.334Z -->

This is not currently possible.  One workaround would be to make your Object View a single tab, which is a single Workshop module, and then put your tabs in that module.  Workshop buttons can toggle between Workshop tabs, so you could configure your module as you would like with the ability to flip between tabs.

If you already have multiple Object View Modules, you could make a parent module that embeds each of these pre-existing modules, which would limit the amount of refactoring this would involve.
