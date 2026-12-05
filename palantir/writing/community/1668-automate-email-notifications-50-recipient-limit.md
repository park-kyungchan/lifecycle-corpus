---
title: "Automate email notifications -- 50 recipient limit?"
source_url: "https://community.palantir.com/t/1668"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e05a7dad652e8faae357c525d2eb2e7b673c0dc2141b071313e78d01f008bbba"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Automate email notifications -- 50 recipient limit?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-28T22:12:02.705Z updated=2024-10-28T22:12:02.705Z -->

It’s possible to use a Function to define the recipient list for emails triggered as an [Action side effect](https://www.palantir.com/docs/foundry/action-types/notifications/). It can only be sent to a max of 50 recipients, however. Is this same limitation enforced for emails sent by [Automate](https://www.palantir.com/docs/foundry/automate/effect-notification/)?

Fundamentally, I’m looking for a way to dynamically generate a list of 50+ users and send them an email, either through an Action or Automation.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-29T22:25:47.800Z updated=2024-10-29T22:25:47.800Z -->

Hi @user, Automate can send notifications to up to 10,000 recipients (see [limits](https://www.palantir.com/docs/foundry/automate/limits/)). Recipients can be either a statically defined list of users and groups or dynamically generated from properties of the affected objects containing user or group IDs ([example](https://www.palantir.com/docs/foundry/automate/example-dynamic-contract-owner/)).
