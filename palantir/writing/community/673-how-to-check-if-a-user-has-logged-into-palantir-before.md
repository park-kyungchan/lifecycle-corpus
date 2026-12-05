---
title: "How to check if a user has logged into Palantir before?"
source_url: "https://community.palantir.com/t/673"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cad8a7c666df9d9a1fdcfce66ea62d1ea5b1c29fdffeb74aa44c540e06de626e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# How to check if a user has logged into Palantir before?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T16:31:10.713Z updated=2024-07-09T16:31:10.713Z -->

I’m looking for a way to verify if a user has previously logged into Palantir. The documentation doesn’t seem to provide a direct method for this. Is there a feature or a workaround that can be used to track user logins, including a history of past logins?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-09T17:10:45.588Z updated=2024-07-09T17:10:45.588Z -->

You can get a list of (up to 10) recent logins for your own user ID with:

```
curl -X POST \
    -H "Content-type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    "https://$HOSTNAME/multipass/api/user-logins?size=1" \
    -d '["<user ID>"]'

```

However, fetching recent logins for other users requires administrative permissions, so is generally not allowed.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-09T17:22:54.535Z updated=2024-07-09T17:22:54.535Z -->

Thanks! So I have a client request to check if a particular user has ever logged into foundry/ a specific foundry workspace. Is there any way in which I can check for that?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-09T17:39:16.555Z updated=2024-07-09T17:39:16.555Z -->

No, only platform admins can do that (with the above API).

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-07-11T22:17:36.998Z updated=2024-07-11T22:17:36.998Z -->

[Audit Logs](https://www.palantir.com/docs/foundry/security/audit-logs-overview/) are an appropriate and effective way for an Organization administrator to retrieve this information. A user login event will have the [userLogin category](https://www.palantir.com/docs/foundry/security/audit-log-categories), and [per the documentation](https://www.palantir.com/docs/foundry/security/audit-logs-overview/#audit2-logs), in Audit V2, this category can be accessed via either a single object field `_category` or an array field `_categories` within the `request_params` JSON column. I believe that for the login event, a single object field `_category` is used.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-07-16T09:21:19.432Z updated=2024-07-16T09:23:17.609Z -->

You can check if a user has *ever* logged in to Foundry by just checking if their user account exists. Accounts are generally not created until first login.

You can see this at <YOUR_FOUNDRY_URL>.com/workspace/settings/users → Or navigating from the gear icon in the lower left.

Sometimes user accounts are pre-registered, but even then the UI will tell you that the user is pre-registered and not actually created.
