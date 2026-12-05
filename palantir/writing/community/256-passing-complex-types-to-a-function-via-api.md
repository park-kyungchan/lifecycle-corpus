---
title: "Passing complex types to a Function via API"
source_url: "https://community.palantir.com/t/256"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6ebbe428649f4ec086afca823053ddb8c4933299672af8bafbac867e9706f9c3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Passing complex types to a Function via API

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-22T09:10:05.761Z updated=2024-05-22T09:10:05.761Z -->

We’re building a Function that creates multiple objects based on the input parameters, which will be used through the Foundry API. One parameter is a map of strings to lists of strings (i.e. `[key: string]: string[]` in TS), but we are not able to use this data type in Actions to call the Function. Our workaround is currently passing this parameter as a JSON-encoded string, which is not an ideal workaround.

Is there a better workaround, for example a way to call the Function directly without an Action?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-22T10:52:49.038Z updated=2024-05-22T12:33:04.626Z -->

Function backed actions are just one way to trigger functions, but you can use functions outside of actions.

In workshop for example: [docs](https://www.palantir.com/docs/foundry/functions/use-functions/)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-22T17:51:01.744Z updated=2024-05-22T17:51:01.744Z -->

Thanks @user! That’s helpful, but in this case we are specifically looking to trigger this Function through an API call. What would be ideal is something like a [Query](https://www.palantir.com/docs/foundry/functions/query-functions/), but allowing Ontology edits. Does that make sense?
