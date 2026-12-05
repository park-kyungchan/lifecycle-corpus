---
title: "How to check what is the current user in a function?"
source_url: "https://community.palantir.com/t/7633"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c18959a7e6b2d3fe097b0b27e40da46acea194e99b6bf97cfdfc307c10992be5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to check what is the current user in a function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-12-04T19:17:27.902Z updated=2026-12-04T19:17:27.902Z -->

I want to check what is the current user calling a function. So I want to access the current user rid, as part of a Foundry function (e.g. TS v2).

How can I check this ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-12-04T19:17:32.283Z updated=2026-12-04T19:17:32.283Z -->

Here is a code snippet

```
import { Client } from "@osdk/client";
import { Admin } from "@osdk/foundry";

export default async function whoAmI(client: Client): Promise<string> {
  const me = await Admin.Users.getCurrent(client);
  return me.id; // the caller's user ID
}

```
