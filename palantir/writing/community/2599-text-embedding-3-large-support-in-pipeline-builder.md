---
title: "Text Embedding 3 Large Support in Pipeline Builder"
source_url: "https://community.palantir.com/t/2599"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "83d1dbf94be8eda896f10c9b1f4443452e8dc99c092235d4f9d4f7c6935845d6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Text Embedding 3 Large Support in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-21T20:00:22.743Z updated=2025-01-21T20:00:22.743Z -->

On my foundry stack we observe Text Embedding 3 Large in model catalog, but not as an option for text embeddings in Pipeline Builder.

Is this behavior expected? Or when can we expect to be able to leverage Text Embedding 3 Large in pipeline builder’s embed text transform?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-21T20:06:00.359Z updated=2025-01-21T20:06:00.359Z -->

Hey there! Right now embeddings 3 large outputs an embedded vector that is too large to be input to the ontology. As a result, we have blocked support for embedding 3 large until the ontology can support indexing on the larger embedded vector!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-21T20:10:32.690Z updated=2025-01-21T20:10:32.690Z -->

Hey David, how about text-embedding-3-small?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-01-21T20:13:21.565Z updated=2025-01-21T20:13:21.565Z -->

Text to Embeddings 3 small is supported @user
