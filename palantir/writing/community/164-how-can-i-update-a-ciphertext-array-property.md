---
title: "How can I update a ciphertext array property?"
source_url: "https://community.palantir.com/t/164"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8bb03f583ba514334503a7c7f789fd5fe2ac37ff6b6f2ed4168f84e93d96fa75"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I update a ciphertext array property?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-26T22:43:11.368Z updated=2024-05-02T16:10:38.204Z -->

If I have a ciphertext object type property, how can I encrypt and append new values?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-29T11:21:37.093Z updated=2024-04-29T11:21:37.093Z -->

It is not currently possible to encrypt and append a CipherText value to a CipherText array property. An array of CipherText values can only be updated by appending the plaintext value to the array in the upstream dataset and then re-building the pipeline to encrypt the values of the array and sync to the Ontology.
