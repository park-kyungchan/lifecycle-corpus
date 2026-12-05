---
title: "Estimate compute usage with token counts in Pipeline Builder"
source_url: "https://community.palantir.com/t/554"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7c16d560914aca3bcc94cf4f2ed476a51e11843e38379f675d9fd38d1eeb12ac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Estimate compute usage with token counts in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-28T04:00:53.042Z updated=2024-06-28T04:00:53.042Z -->

## [Estimate compute usage with token counts in Pipeline Builder](https://www.palantir.com/docs/foundry/announcements/2024-06/#estimate-compute-usage-with-token-counts-in-pipeline-builder)

Token count metrics are now available for Pipeline Builder previews and trial runs that use OpenAI models. This feature provides more visibility into compute usage before deploying pipelines, giving users more control over compute usage and costs.

`Use LLM` node previews and downstream transforms now feature a total estimated token count when using OpenAI models. Trial runs also display the total estimated token count for the number of rows run.

[![ecu1-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/1d757bd2bb1a12200634b2d77b8af145a6b82455_2_690x150.png)ecu1-11754×383 117 KB](https://canada1.discourse-cdn.com/palantir/original/1X/1d757bd2bb1a12200634b2d77b8af145a6b82455.png)

*The approximate token count for rows in a Use LLM node preview.*

[![ecu2-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/96622335bb2baa0d966af580fb4f446688a0f46a_2_690x368.png)ecu2-11715×915 72.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/96622335bb2baa0d966af580fb4f446688a0f46a.png)

*The approximate token count displayed in a trial run.*

Note that token counts are not provided for cached results, since no additional tokens are used.

Learn more about [Pipeline Builder previews](https://www.palantir.com/docs/foundry/pipeline-builder/outputs-preview-pipeline/) and [trial runs](https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/#trial-runs).
