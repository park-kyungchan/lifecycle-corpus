---
title: "What's the FoundryAPI rate limit?"
source_url: "https://community.palantir.com/t/1611"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "26e61d9f6992feec78c037f8f7e5fd2619e98603cfc120d13c9987a5264ec34c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What's the FoundryAPI rate limit?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-23T08:00:03.802Z updated=2024-10-23T08:06:19.786Z -->

What’s the Foundry API rate limit? The [documentation](https://www.palantir.com/docs/foundry/api/general/overview/limits/) just says that there is one but gives no indication of what it is.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-13T15:12:13.746Z updated=2024-11-13T15:12:13.746Z -->

There is some information in the [docs](https://www.palantir.com/docs/foundry/api/general/overview/limits/) - sharing a snippet below

# Limits

We implement rate limits on requests to Foundry APIs to safeguard the system from being overwhelmed by excessive data and to fairly allocate system resources.

Be advised that these restrictions and allocations may be subject to alterations.

Callers should not rely on counting requests, but should instead implement exponential backoff in response to `429` and `503` responses.

## Concurrency Limits

- Individual users can make up to 30 concurrent requests at a time.

- OAuth2 apps have no fixed concurrency limit at this time.

Concurrent requests over the limit will get throttled and receive a `429` error.
