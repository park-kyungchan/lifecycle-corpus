---
title: "Retries in REST API webhook settings?"
source_url: "https://community.palantir.com/t/3357"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6c1afcc064efd999dea5999512746d860593baea8cd56bd4637e0b0c9e2a7b88"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Retries in REST API webhook settings?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-01T15:58:56.969Z updated=2025-04-01T15:58:56.969Z -->

in the REST API legacy webhooks using magritte-rest-v2, there was a `retryable-status-codes` option to retry on specific HTTP status codes, is there still an option like that in the current REST API webhook UI? or do I need to implement that in a function?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-01T16:39:14.418Z updated=2025-04-01T16:39:14.418Z -->

Confirmed that the UI does not natively feature this and I would need to do that via external functions
