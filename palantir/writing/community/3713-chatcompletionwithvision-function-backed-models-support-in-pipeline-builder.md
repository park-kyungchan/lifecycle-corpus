---
title: "ChatCompletionWithVision() function backed models support in pipeline builder?"
source_url: "https://community.palantir.com/t/3713"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "485518b79e9b492a7dc0a3e12c78af42a41d9ebc147ae6d0df61e8b94879324f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# ChatCompletionWithVision() function backed models support in pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-29T13:42:32.240Z updated=2025-04-29T13:42:32.240Z -->

I have a repository of custom, function backed models, attached below. The issue is, my function: `GrokTPrivateCluster` backing my model is tagged w/ decorator: `@ChatCompletionWithVision()`, which is not showing up in the registered models dropdown in pipeline builder (image also attached).

the use_llm block is using a `page_media_reference` as input, which could be the reason it’s not working as that conflicts with the comments i found in the decorator.. however i wouldn’t think builder would auto-recognize that the input is different and hide it from the selection?

> /** Generate contextually relevant text responses based on multi-turn and multi-user text and image conversation history. Ask questions about images you pass in as URLs or base64 strings. */

[![builder_frontend](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4b3169bc2e928770e277dfb613f960101e473367_2_572x500.png)builder_frontend925×808 63.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4b3169bc2e928770e277dfb613f960101e473367.png)

[![function_code](https://canada1.discourse-cdn.com/palantir/original/2X/b/b7fc88c93e3dff0b602201fccfc5a1235e2d7736.png)function_code623×337 30.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b7fc88c93e3dff0b602201fccfc5a1235e2d7736.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-02T13:23:33.128Z updated=2025-05-02T13:23:33.128Z -->

Hi there! It seems like this functionality isn’t working for Pipeline Builder just yet. We should have this working soon.
