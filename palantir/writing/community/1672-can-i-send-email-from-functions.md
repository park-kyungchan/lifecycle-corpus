---
title: "Can I send email from Functions?"
source_url: "https://community.palantir.com/t/1672"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "db2e8fdf140cd9294f6f2ac761bc5521e5febebf8343a02714236d160bf1194a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Can I send email from Functions?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-29T11:53:19.360Z updated=2024-10-29T11:53:19.360Z -->

I would like to dynamically compute a st of users and then them a dynamically computed message body.

Is it possible to send this email from a function (written in a code repository) ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-29T13:18:39.789Z updated=2024-10-29T13:18:39.789Z -->

Note that [Actions](https://www.palantir.com/docs/foundry/action-types/notifications/) can send an email with a function-backed recipient list and message body. Unless you need to send more than 50 emails at once, this should be your first choice.

If you absolutely need more than 50 recipients, Palantir does have an internal API to send emails. Palantirians reading this-- the name to look for is `email-service`. For non-Palantirians reading this, talk to your Palantir support team and they may be able to get you set up.

You could also use a third party solution like SendGrid or the Outlook API. As long as egress is approved appropriately you can use any sort of SMTP API.
