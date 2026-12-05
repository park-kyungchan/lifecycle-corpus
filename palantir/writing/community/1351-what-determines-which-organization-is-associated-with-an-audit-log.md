---
title: "What determines which organization is associated with an audit log?"
source_url: "https://community.palantir.com/t/1351"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9407b6a24de8b46e93b56db7f8b0b3bf6d8a400d6981944a62fa3e26cd510cfd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# What determines which organization is associated with an audit log?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-23T19:38:44.613Z updated=2024-09-23T19:38:44.613Z -->

For events that interact with multiple organizations, which audit log dataset will the resulting events appear in?

For example, let’s say I have orgs A, B, and C.

- If a user from org A who is a guest in org B looks at a dataset that is protected by org B’s marking, will the data access audit log appear in the dataset for org A or B?

- If a user from org A, adds a user from org C, to a group that is only visible to org B, which org’s audit log will have the change event?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-23T19:41:34.641Z updated=2024-09-23T19:41:34.641Z -->

Hi @user,

Audit logs are attributed to an organization based on the user who performs the actions. For both of your examples:

- If a user from org A who is a guest in org B looks at a dataset that is protected by org B’s marking, will the data access audit log appear in the dataset for org A or B? → This audit log will appear in org A’s dataset.

- If a user from org A, adds a user from org C, to a group that is only visible to org B, which org’s audit log will have the change event? → This audit log will also appear in org A’s dataset.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-25T12:52:35.147Z updated=2024-09-25T12:52:35.147Z -->

Thanks @user! What about actions taken by 3rd Party Application service users? They are not natively members of any Organizations.
