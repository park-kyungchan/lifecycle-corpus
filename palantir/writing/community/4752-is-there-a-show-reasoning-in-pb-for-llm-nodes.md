---
title: "Is there a \"show reasoning\" in PB for LLM nodes?"
source_url: "https://community.palantir.com/t/4752"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "764354b18d54cb47b8ddd1dc4c510b56d15d56036eb05e5342862d64261fc2f7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a "show reasoning" in PB for LLM nodes?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-08-12T13:16:33.408Z updated=2025-08-12T13:16:33.408Z -->

Is there a way to bring some explainability to pipeline-builder LLM processing, like the explainability sidebar in AIP Logic ?

Context: I’m trying to process document to do some entity extraction. With this prompting, it works but not on all document and not always consistently. In order to understand what is missing in the prompting, I need to have clarity about where the models are failing in their reasoning.

How can I investigate the model reasoning in pipeline builder ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-12T13:37:35.488Z updated=2025-08-12T13:37:35.488Z -->

Hi! You can use this feature built into the trial runs panel of the UseLLM node to “Show raw prompt and output” for more transparency into your run results. It’s designed to assist during the iteration process as you’re finetuning the prompt!

[![Screenshot 2025-08-12 at 9.35.06 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/26504ba3bb2a7f13d43cde7c1c24ff9fda0d89d7_2_690x200.png)Screenshot 2025-08-12 at 9.35.06 AM1444×420 174 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/26504ba3bb2a7f13d43cde7c1c24ff9fda0d89d7.png)[![Screenshot 2025-08-12 at 9.35.22 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/51795155d9b7e803cd65e228d19836b03a7f3012_2_687x500.jpeg)Screenshot 2025-08-12 at 9.35.22 AM1358×988 109 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/51795155d9b7e803cd65e228d19836b03a7f3012.jpeg)
