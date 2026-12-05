---
title: "Get a chat session history via OSDK"
source_url: "https://community.palantir.com/t/4179"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6997986f136294bd942c90135bbe22f4abbb7f858d10965d3a5b028f8acb79be"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Get a chat session history via OSDK

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-10T16:49:19.641Z updated=2025-06-10T16:49:19.641Z -->

Hello,

I want to fetch the content of an AIP Agent chat session via API call. I see this is doable with [an endpoint](https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/contents/get-content/?productId=foundry&slug=aip-agents-v2-resources&slug=contents&slug=get-content) but can I fetch this via the built-in SDK ?

I only see documentation for the “execute” endpoint:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/006002adabbd7f75365362dbd6a12563152d4db8_2_690x175.png)image1167×296 27.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/006002adabbd7f75365362dbd6a12563152d4db8.png)

And I also only see this endpoint in the generated SDK.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-10T17:29:30.825Z updated=2025-06-10T17:39:35.576Z -->

It looks like you are executing the agent as a function right? If you want to load the entire content of that session, you need to use a separate API call to [getContent](https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/contents/get-content/). It’s not possible to use the agent function to load this content.

Agents as functions provides a simplified abstraction for generation new completions for your specific agent, and can be included in your custom generated OSDK

For a wider list of capabilities for interacting with your agent/sessions, you need to use the [platform APIs](https://www.palantir.com/docs/foundry/api/v2/aip-agents-v2-resources/agents/agent-basics/), and interact with those through the generic platform SDK instead
