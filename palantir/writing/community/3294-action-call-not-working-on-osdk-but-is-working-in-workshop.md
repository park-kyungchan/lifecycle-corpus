---
title: "Action call not working on OSDK, but is working in Workshop"
source_url: "https://community.palantir.com/t/3294"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-25"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7f4468341b01a77c82de2c50dc8713b1458628e4b5c35021cff67c5159ac5a7f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Action call not working on OSDK, but is working in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-25T17:25:36.969Z updated=2025-03-25T17:25:36.969Z -->

I’m trying to build an OSDK app that is running into errors when trying to run an action.

The same action works when running in a workshop app - which points towards there being an issue with the parameters being passed to the function when calling the action in OSDK.

When I inspected the networking tab for the action being submitted in workshop it seemed like the parameters were wrapped up in a way that was dissimilar to how the request is made in the “apply” step of an action in OSDK. So it doesn’t seem I can recreate that entirely locally.

The error message I’m seeing includes some of the following information:

```
  "errorCode": "INVALID_ARGUMENT",
  "errorName": "FunctionExecutionFailed",
  "message": "RemoteError: NOT_FOUND ObjectSet:NoRelationFoundForId....

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-28T10:26:18.218Z updated=2025-03-28T10:38:51.003Z -->

Hi all,

The issue here was caused by a permission issue on links, not the actual parameters being passed.

The action in use was backed by a function which, in its execution, used links between objects. In the Dev Console app, I had not included the links in the resources.

Once all of the links that were being used by the function, action and OSDK app were included it worked.

Thanks,

Seamus
