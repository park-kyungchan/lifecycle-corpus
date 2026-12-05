---
title: "How can I check if the user is currently member of a group?"
source_url: "https://community.palantir.com/t/7634"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b2b0c0f82ba68ba1fa7c09b5029b9d3797dbe2ff797cacbf146d5b23be528ada"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I check if the user is currently member of a group?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-12-04T19:18:42.492Z updated=2026-12-04T19:18:42.492Z -->

I want to check if my current user is member of a group. How can I check this via a function (e.g. TSv2) ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-12-04T19:18:57.642Z updated=2026-12-04T19:18:57.642Z -->

Here is a code snippet

```
import { Client } from "@osdk/client";
import { Admin } from "@osdk/foundry";
import { UserFacingError } from "@osdk/functions";

// Simplest (Public Beta endpoint)
export async function isCurrentUserInGroup(client: Client, groupId: string): Promise<boolean> {
  const { data } = await Admin.Groups.listCurrent(client, { preview: true });
  return data.some((g) => g.id === groupId);
}

// Stable endpoints, transitive, paged
export async function isCurrentUserInGroupStable(client: Client, groupId: string): Promise<boolean> {
  const me = await Admin.Users.getCurrent(client);
  let pageToken: string | undefined;
  do {
    const page = await Admin.GroupMemberships.list(client, me.id, {
      transitive: true,
      pageSize: 1000,
      pageToken,
    });
    if (page.data.some((m) => m.groupId === groupId)) return true;
    pageToken = page.nextPageToken;
  } while (pageToken);
  return false;
}

```
