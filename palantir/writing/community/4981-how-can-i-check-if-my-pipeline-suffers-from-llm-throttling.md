---
title: "How can I check if my pipeline suffers from LLM throttling?"
source_url: "https://community.palantir.com/t/4981"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "04fd1067349cb57599ee7e14d45126829a0b877ea5a7b95c201267158aad9470"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I check if my pipeline suffers from LLM throttling?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-08T11:32:24.002Z updated=2025-09-08T11:32:24.002Z -->

Hi Pipeline Builder team,

Is there a way to check if my pipeline is suffering from throttling?

I would like to increase the efficiency of my pipeline which has many LLM boards and someone suggested looking into throttling.

Thanks a lot,

Thor

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-09-08T19:45:07.115Z updated=2025-09-08T19:46:32.639Z -->

Hey! Are there any nulls coming back as outputs of your LLM? Or are the outputs as expected but the build is slower than what you’re expecting?

This could also be helpful to look at if you want to see the specific AIP usage + limits for the models you’re using: https://www.palantir.com/docs/foundry/aip/llm-capacity-management/
