---
title: "Alternative to MCP - Foundry API Documentation for LLMs?"
source_url: "https://community.palantir.com/t/4962"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2e199bf6a7b304ff9d3be6e3b130415534d5524427edb5b5cd85b3f1b52bc534"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Alternative to MCP - Foundry API Documentation for LLMs?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-09-05T13:33:46.649Z updated=2025-09-05T13:33:46.649Z -->

The MCP server of Foundry is great, but I would like to avoid any LLM deleting things by mistake.

Bonus: Is it possible to turn off deletion/gate some particular actions ?

As an alternative: is there a write-up of the Platform API that Foundry exposes ([https://www.palantir.com/docs/foundry/api/v2/general/overview/introduction/](https://www.palantir.com/docs/foundry/api/v2/general/overview/introduction/) ) in a format digestible and usable by LLMs ? Some kind of markdown version of it for example ?

I found https://github.com/palantir/foundry-platform-python but it’s not really something ready to go for this purpose.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-09-08T07:01:48.520Z updated=2025-09-08T07:01:48.520Z -->

As a note, from https://www.palantir.com/docs/foundry/palantir-mcp/security#write-access in the meantime:

`All tools that can perform write actions are either non-destructive or require a human to approve the changes.`

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-11-17T19:14:00.329Z updated=2025-11-17T19:14:00.329Z -->

Not available yet but we are working on a new feature named Ontology-MCP which will let you convert any Dev Console application to an MCP server. this will include Platform API you enabled on that Dev Console application.

With that you should be able to control with APIs you are enabling.

#ontology-MCP
