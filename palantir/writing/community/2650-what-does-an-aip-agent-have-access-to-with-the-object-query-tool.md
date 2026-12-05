---
title: "What does an AIP agent have access to with the Object Query tool?"
source_url: "https://community.palantir.com/t/2650"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f5e631265cbf0bda5f06aade7d84c7107cfe960eed5c02cc5239f24077b46bba"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What does an AIP agent have access to with the Object Query tool?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-27T11:05:36.399Z updated=2025-01-27T11:05:36.399Z -->

I was wondering what an AIP Agent would have access to when configured with the Object Query Tool? Is it able to read the property name, the api name, the description? Does it get the top values of each property too?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-27T11:08:31.853Z updated=2025-01-27T11:08:31.853Z -->

The agent will be able to see the API name of the property and it’s description if available. If there is no description, the agent will be able to see the property name configured in ontology manager. **This means that you can give the agent much more context about a property by filling in the description, enabling it to query the right properties more consistently.**

In terms of top values, the agent must use the tool to run an aggregation in order to determine these. This is generally fine given the agent can run this with chain of thought, but if this is an important step you might want to nudge the agent to do this in the tool description or in it’s task prompt.
