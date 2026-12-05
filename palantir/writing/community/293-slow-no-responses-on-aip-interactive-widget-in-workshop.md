---
title: "Slow/no responses on AIP Interactive Widget in Workshop"
source_url: "https://community.palantir.com/t/293"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "696e14394a0f102ca83ac5aa691bbdf54988b3edaf45beb8c705be6944fe6e1f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Slow/no responses on AIP Interactive Widget in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:24:58.897Z updated=2024-05-31T15:24:58.897Z -->

I’m using the AIP interactive widget in Workshop to power an AIP use case that involves triangulating the source of error for vehicles in need of service via follow-up questions.

Sometimes the interactive widget take very long to provide a response, or provides no response at all while being stuck on the “Updating application state” spinner.

How can I understand why and when this slowdown or failure to respond happens, as I gear up my application for a production release?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T11:13:07.768Z updated=2024-06-03T11:13:07.768Z -->

Hey Sharan, one way to debug agent performance is to look at the handoff by clicking the little eye icon to see which tools it is trying to use. Sometimes, agents might get stuck failing trying to use a specific tool.

In these cases, it may help to update your system prompt or tool description if you are using a custom tool like a function.

Are you seeing failed tool calls when you inspect the agent’s reasoning?

![image](https://canada1.discourse-cdn.com/palantir/original/1X/237a8505e8bd8228a20fa9ba23bd922efc295fdf.png)
