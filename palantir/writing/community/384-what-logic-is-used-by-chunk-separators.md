---
title: "What logic is used by \"Chunk Separators\"?"
source_url: "https://community.palantir.com/t/384"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4a261c407e6e25f9e65125f666963c9dfd07656f0e79fecf6b72018141dc49ad"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# What logic is used by "Chunk Separators"?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-07T09:36:12.749Z updated=2024-06-07T09:36:12.749Z -->

The “Chunk String” transform block in Pipeline Builder comes with an option to add separators. The text below explains that Pipeline Builder will TRY to keep paragraphs, sentences, and words together.

What is the logic behind TRYING? Is this some badness measure, or just “split on the nearest separator”?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-07T09:45:43.100Z updated=2024-06-07T09:45:43.100Z -->

We use an implementation of the algorithm used by java-langchain found [here](https://github.com/HamaWhiteGG/langchain-java/blob/df36bdc42caba76692b3c82713f8510f77d0fbae/langchain-core/src/main/java/com/hw/langchain/text/splitter/RecursiveCharacterTextSplitter.java). We don’t follow this to the letter but it’s the same idea.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-07T10:38:48.267Z updated=2024-06-07T10:39:19.617Z -->

So basically you just find the nearest chunk separator that is still under the limit. (There’s no hierarchy of separators. Each is as good as the next one.)
