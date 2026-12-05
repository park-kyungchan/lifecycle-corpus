---
title: "How can I import a compute-module-backed-function in a normal Typescript v1, v2 or Python function?"
source_url: "https://community.palantir.com/t/4170"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "cc78760dd6814291b6fa80581502ef22203d69dea93289dbb37ad73bf49402ca"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I import a compute-module-backed-function in a normal Typescript v1, v2 or Python function?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-10T13:09:25.152Z updated=2025-06-10T13:09:25.152Z -->

I wrote a compute module which exposes some functions.

I want to be able to call those functions from another function. Usually functions that can be called from other functions are named “Query()” but what is the equivalent with Compute modules ?

How can I call a compute-module backed function from a normal typescript v1, v2 or python function ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-06-10T13:11:16.956Z updated=2025-06-10T13:11:16.956Z -->

This is possible.

Once in Compute module, you can “include an API” to add an API to the function exposed by the compute module.

In compute module:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1baa3dd14991db82ab61338080090c13650cff20_2_690x471.png)image1229×840 57.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1baa3dd14991db82ab61338080090c13650cff20.png)

Adding an API name will make the function available from a standard repository.

In Code Repository:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1baa3dd14991db82ab61338080090c13650cff20_2_690x471.png)image1229×840 57.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1baa3dd14991db82ab61338080090c13650cff20.png)

Note: Make sure your functions are tied to the same Ontology !

If your compute module function is deployed to Ontology A and your code repository imports Object Types from Ontology B, it won’t be able to import your compute-module-backed function !
