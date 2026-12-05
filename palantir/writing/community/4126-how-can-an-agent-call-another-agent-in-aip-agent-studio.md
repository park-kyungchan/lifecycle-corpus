---
title: "How can an Agent call another agent in AIP Agent studio?"
source_url: "https://community.palantir.com/t/4126"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cb3abd10b6a246e2ef1afd0e47c65d0d9713b59ce95f9931807c5d9e94e17760"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can an Agent call another agent in AIP Agent studio?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-06T07:34:56.475Z updated=2025-06-06T07:34:56.475Z -->

I want to create specialized agents and call them from a main agent. (for example an agent specialized in Sales, then one in procurement, etc. all called from a main agent)

How can I do so ? Is it possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-06T23:20:36.369Z updated=2025-06-06T23:20:46.045Z -->

We’re still working on supporting this in a first-class manner but for now you can use [Agents as Functions](https://www.palantir.com/docs/foundry/agent-studio/agents-as-functions/) in order to do this! As long as you publish your agent as a function then other agents can use it as a tool, which basically gets you a multi-agent workflow.
