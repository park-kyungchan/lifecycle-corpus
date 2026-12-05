---
title: "Examples and explanations for restricted view user attributes"
source_url: "https://community.palantir.com/t/817"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e85da2e3236419db8ddbd07eda3e866ae294d7d9ed4371dac01dca8c9e16c5b3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Examples and explanations for restricted view user attributes

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-23T18:58:54.852Z updated=2024-07-23T18:58:54.852Z -->

Are there descriptions or examples for the different user attribute options available in restricted view policies? For instance what is the difference between “Group ID” vs “Authorized Group ID” or  “Marking ID” vs “Organization Marking ID”?

![image](https://canada1.discourse-cdn.com/palantir/original/1X/89cbad3bdf5c16c44595a5b4410cffc277f8f3ef.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-24T11:55:27.000Z updated=2024-07-24T11:58:08.021Z -->

The different concepts (Groups, Organizations, Markings) are explained [here](https://www.palantir.com/docs/foundry/security/orgs-and-spaces/) and the following sections.

“Authorized Group IDs”  are most likely not revelant for you and are used for very specific Scoped session use cases, so you can ignore those.

Its possible to be member of a group but open a scoped session where this group is not applied anymore.

You can find documentation on this [here](https://www.palantir.com/docs/foundry/administration/configure-scoped-sessions/).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-24T13:24:00.639Z updated=2024-07-24T16:54:12.552Z -->

Thanks @user.

Just to clarify the difference between “Marking IDs” and “Organization Marking IDs” - If I have an Organizations’ marking ID, (e.g. aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee) in a column, will the normal “Marking IDs” option work or will I need to explicitly select “Organization Marking ID”?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-25T07:51:20.164Z updated=2024-07-25T07:51:20.164Z -->

> Just to clarify the difference between “Marking IDs” and “Organization Marking IDs” - If I have an Organizations’ marking ID, (e.g. aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee) in a column, will the normal “Marking IDs” option work or will I need to explicitly select “Organization Marking ID”?

If that column represents an organization, so if it is defined [here](https://www.palantir.com/docs/foundry/platform-security-management/manage-orgs-and-spaces/#organizations), then you will need to select an “Organization Marking ID”.

If it is defined in [this](https://www.palantir.com/docs/foundry/platform-security-management/manage-markings/) tab, you need to select “Marking IDs” .
