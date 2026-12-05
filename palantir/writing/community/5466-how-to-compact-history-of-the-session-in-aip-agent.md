---
title: "How to compact history of the session in AIP Agent?"
source_url: "https://community.palantir.com/t/5466"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d3d5006bb877b00f7920a02b24f44c50b43b9bd8e3ccc084c855c66aebf3cfb3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to compact history of the session in AIP Agent?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-17T11:07:23.360Z updated=2025-11-17T11:07:23.360Z -->

I have users who might not create new sessions in AIP Agents and instead want to continue previous discussions.

Is it possible and if so, how, to compact the history of the session in AIP Agent ?

It seems that after the context length of the Agent is filled, older messages of the session are dropped.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-17T18:02:14.831Z updated=2025-11-17T18:02:14.831Z -->

High level solutions:

- Level 0 = ask the Agent to “summarize” the current discussion/what it sees, regularly. This way, this acts as a “summarization” or “history compaction”, and even if older messages are lost, the content is persisted forward.

- Level 1 - Create a “memory” variable. e.g. create a `memory_summary` variable and prompt the LLM to consult `memory_summary` instead of re-reading the full history. Ask the LLM to store context in this variable. Can also be multiple variables (“facts”, …)

- Level 2 - Make it more deterministic by using a function. e.g. create a tool (function, e.g. `SummarizeConversation`) configured to “automatic variable update” for this application state. The function can take the latest exchange or a short excerpt the model pastes in + the current memory_summary, and returns an updated, capped-length summary. You can then ask the Agent to call `SummarizeConversation` after answering each user message (or when the summary seems stale/too long).

- Future - Wait for the feature to be implemented in the product itself, no timeline attached yet.
