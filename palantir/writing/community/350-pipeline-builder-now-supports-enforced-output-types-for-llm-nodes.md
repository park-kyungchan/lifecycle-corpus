---
title: "Pipeline Builder now supports enforced output types for LLM nodes"
source_url: "https://community.palantir.com/t/350"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6d7ec441fa5f8ea7864b2e818878789f26a99cd2f31f8ce7df8fc20aee93819a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Pipeline Builder now supports enforced output types for LLM nodes

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T08:00:03.124Z updated=2024-06-05T08:00:03.124Z -->

## [Pipeline Builder now supports enforced output types for LLM nodes](https://www.palantir.com/docs/foundry/announcements/2024-05/#pipeline-builder-now-supports-enforced-output-types-for-llm-nodes)

You can now specify the output types of your `Use LLM` nodes in Pipeline Builder! These functionalities ensure consistent output types, enhancing your ability to maintain data type consistency and optimize data processing within your pipelines.

**How to enforce output type in the `Use LLM` node:**

1. 

Ensure that your Foundry frontend instance is updated to v6.321.0 or higher.

2. 

Add a `Use LLM` node to your pipeline. If you use a template, submit the template first to get to the prompt page.

3. 

On the prompt screen, locate the **Output type** field and select the desired output type from the dropdown menu.

[![pbn1](https://canada1.discourse-cdn.com/palantir/optimized/1X/0a73ed7fc92138217d1f6789195105caf3242998_2_690x303.png)pbn11200×527 43.7 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0a73ed7fc92138217d1f6789195105caf3242998.png)

*Use the dropdown menu to specify an output type for your Use LLM node.*

For entity extraction, you can also specify the output types inside a struct to provide more flexibility and control over your data outputs.

[![pbn2](https://canada1.discourse-cdn.com/palantir/optimized/1X/592ca048f2f83a2cf286b11531518c6e2ac65e76_2_690x468.png)pbn21208×821 54.2 KB](https://canada1.discourse-cdn.com/palantir/original/1X/592ca048f2f83a2cf286b11531518c6e2ac65e76.png)

*Example of a struct output type containing an array, a string, and an integer.*

[Learn more about using LLMs in Pipeline Builder from our documentation.](https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-28T14:10:02.994Z updated=2024-10-28T14:10:02.994Z -->

Currently, the enforced output type feature in the LLM block is not exposed or usable as an API outside of Pipeline Builder
