---
title: "Can you limit the set of objects used for semantic search in agent studio?"
source_url: "https://community.palantir.com/t/3833"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f68c84398c4a4e80e8bc5a4b8006dc118415fe71d56b423a55ff7a1caec2a9b4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can you limit the set of objects used for semantic search in agent studio?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-12T09:35:16.827Z updated=2025-05-12T09:35:16.827Z -->

I’m trying to utilise the semantic search tool in agent studio, but I only seem to be able to search over all objects instances for an object type. Is there anyway I can define a prefiltered object set to use for the semantic search?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-12T19:17:27.020Z updated=2025-05-12T19:17:27.020Z -->

Hey @user,

You can define a prefiltered object set by using the AIP Agent in the AIP Interactive Widget. See [this documentation](https://www.palantir.com/docs/foundry/workshop/widgets-aip-interactive/#configure-application-state) on how to embed your agent in Workshop with the widget and map application state.

We are tracking a feature request to add this to AIP Agent Studio directly but for now you will need to go through Workshop’s variable system.
