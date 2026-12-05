---
title: "Pipeline Builder now supports outputting errors in your LLM runs"
source_url: "https://community.palantir.com/t/344"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5983630f92851876c3d818e64d4a19d87ca23bedd8e522f63f3d63e456272b16"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Pipeline Builder now supports outputting errors in your LLM runs

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-05T06:22:54.893Z updated=2024-06-05T06:22:54.893Z -->

## [Pipeline Builder now supports outputting errors in your LLM runs](https://www.palantir.com/docs/foundry/announcements/2024-05/#pipeline-builder-now-supports-outputting-errors-in-your-llm-runs)

You can now configure your LLM output column to contain both the output value and an error message if the row fails, offering easier debugging for LLM-related issues. With this feature, you receive both the LLM response and error message as a struct in your output column. This transparency into LLM errors makes it easier to debug processing issues and understand what is happening behind the scenes with your model. Example error messages may include:

- 

“Context limit exceeded”

- 

“Cannot coerce to provided output type”

- 

“Input prompt is null or empty”

[![llme1](https://canada1.discourse-cdn.com/palantir/optimized/1X/ca27e310a1b25bf7dbb698679e3facf28b936a54_2_690x423.png)llme12050×1258 158 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ca27e310a1b25bf7dbb698679e3facf28b936a54.png)

*Example of an LLM prompt configured to include errors.*

To use this feature:

1. 

In Pipeline Builder, open a Use LLM node and create a prompt.

2. 

Locate the **Output type** section.

3. 

Toggle on the **Include errors** checkbox.

When including LLM error messages, the node output will be a struct type, containing both the regular output value (which can be any supported output type, including a struct) and the associated error message.

[![llme2](https://canada1.discourse-cdn.com/palantir/optimized/1X/20e4556a8e9f10d778c1f5059b62b70687c965ff_2_690x444.png)llme22452×1578 183 KB](https://canada1.discourse-cdn.com/palantir/original/1X/20e4556a8e9f10d778c1f5059b62b70687c965ff.png)

*Example of a struct output type (containing an array, a string, and an integer) with the included error message.*

You can easily switch this feature on or off for flexible error transparency control by deselecting the **Include errors** box.

[Learn more about using LLMs in Pipeline Builder from our documentation.](https://www.palantir.com/docs/foundry/pipeline-builder/pipeline-builder-llm/)
