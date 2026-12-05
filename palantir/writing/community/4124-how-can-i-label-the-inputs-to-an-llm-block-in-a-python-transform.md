---
title: "How can I label the inputs to an LLM block in a python transform?"
source_url: "https://community.palantir.com/t/4124"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dfd6b21306ab61b0313dc847863798aefb72aca44f093268118175a31eda2385"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How can I label the inputs to an LLM block in a python transform?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-05T22:00:57.942Z updated=2025-06-05T22:00:57.942Z -->

Creating some longer LLM inputs in python transforms with 3-4 inputs + some text and labeling. Is there a “correct way” to input this into a Completion Request where I can label what each input is?

I have something like this but am unsure what the ‘ChatMessageRole’ is representing and I want to be able to say “Missing Columns:” + missingColumns within my prompt.

```
request = GptChatCompletionRequest(
            [ChatMessage(ChatMessageRole.SYSTEM, system_prompt), 
            ChatMessage(ChatMessageRole.USER, parsed_input), 
            ChatMessage(ChatMessageRole.USER, missingColumns),
            ChatMessage(ChatMessageRole.USER, extraColumns)]
        )

```
