---
title: "Editing Ontology and Returning Something in Same Function"
source_url: "https://community.palantir.com/t/5009"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0fbc83aaa925231118d8bc26eec5fc0c75de4f6e0d4aeadcd8b26b1406257a17"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Editing Ontology and Returning Something in Same Function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-11T03:07:53.019Z updated=2025-09-11T03:07:53.019Z -->

Hi everyone, wondering how can I conditionally update a property of a set of objects and return the set of updated objects from a single TypeScript function in Foundry, given that ontology edit functions must have a void return type and cannot return values? What are the best workarounds or recommended patterns for chaining edits and returning results in Automate or similar workflows? The reason I want to do this is in subsequent steps, I would like to reference the ontology with previous edits materialized.

The blunt solution would be to chain automates that listens for changes in that property, but ideally I would rather chain actions than creating more automates. If anybody has an idea how best to do this, I would appreciate it!
