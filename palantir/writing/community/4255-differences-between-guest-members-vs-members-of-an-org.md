---
title: "Differences between guest members vs members of an org?"
source_url: "https://community.palantir.com/t/4255"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3931339b72e7060445a222aecc96ce07c6623f88c02cb421fc0d44e5007c660c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Differences between guest members vs members of an org?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-19T09:08:33.338Z updated=2025-06-19T09:08:33.338Z -->

Understand that a user can only have one primary org, but they may be guests of other orgs.

(1) What are the differences in behavior?

It seems like guest members of an org [can’t discover other guest members](https://www.palantir.com/docs/foundry/platform-security-management/manage-orgs-and-spaces/). Are there any other differences?

(2) If a user has org admin role on an org that they are a guest member of, would they still be able to create projects, etc. the same way as primary members of that org?

(3) If a user does not have org admin role on an org, and they’re just guest members, would they still be able to create projects/other resources?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-19T14:42:40.218Z updated=2025-06-19T14:42:40.218Z -->

hey,

regarding differences in guest/non-guest membership of organizations (1), i don’t think i can give a perfect answer and will ask someone else to answer this for you.

for (2) and (3), if a user is a member (guest or non-guest) of an organization whose marking is applied to a space, then permissions to create projects in a space are determined entirely by roles on the space. in particular, the ‘editor’ role shown in the space management UI in control panel should be sufficient for this.

here are some docs on spaces: https://www.palantir.com/docs/foundry/platform-security-management/manage-orgs-and-spaces/#spaces

let me know if that isn’t clear.

angus
