---
title: "How to perform Entity Extraction in Pipeline Builder"
source_url: "https://community.palantir.com/t/7286"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-09-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a83d194df0ebcc5658298155fcc47e310044301cc6d5e3289f8cde89ac31536c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to perform Entity Extraction in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-09-28T14:30:39.309Z updated=2026-09-28T14:30:39.309Z -->

How can I perform entity extraction in Pipeline Builder ? If I have documents, or transcripts of documents, what prompts should I use and how to structure the output to extract specific pieces of information, if present ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-09-28T14:30:42.477Z updated=2026-09-28T14:31:28.628Z -->

When using an LLM node in Pipeline Builder to perform Entity extraction, it is possible to use a prompt that asks the LLM to return key-value pairs, which allow to easily evolve entities to extract.

*Example of prompt for extracting entities in Pipeline Builder*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/fde6f01f8ee2a814d556a1dd748cc2621e0dcd32_2_690x410.png)image2140×1274 254 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fde6f01f8ee2a814d556a1dd748cc2621e0dcd32.png)

A prompt like the following.

```
You are a tool for <industry> extract information from <type of documents> 
You are looking for <type of information>, these are <description>

Your goal is to parse the following page text into an array of JSON structs 
where every entry contains the following fields:
- <key>: <description of what to extract, format, type>
- <key>: <description of what to extract, format, type>
- <key>: <description of what to extract, format, type>

If the text doesn't contain an a <type of information> return null
The output should be a valid JSON (without \n or or other escaping)

```

**Tip: You can as well add the document itself (for vision models) directly by adding the media reference in the prompt !**

You can then extract those key/values via the below transforms

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/87c2ddb83837ea2e85e270b0556199ac83b66faf_2_254x500.png)image1946×3818 548 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/87c2ddb83837ea2e85e270b0556199ac83b66faf.png)
