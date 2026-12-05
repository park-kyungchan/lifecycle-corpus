---
title: "Can you call an ontology action from typescript?"
source_url: "https://community.palantir.com/t/687"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f0ae321e9462ccf71dc89ef75e9cd07a731837a78e6c472e6c22de7d2bb8e845"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can you call an ontology action from typescript?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-10T16:22:22.298Z updated=2024-07-10T16:22:22.298Z -->

We have an existing ontology action that allows users to edit properties of an object. Importantly, we have logging set up on that action using the native capabilities of OMA. We now have another use-case where we are editing the same object, but we need to do some pre-processing + autofilling of values before we call the action. Thus, we’d like to call the existing action from a TS function so that, at the end of the day, the logging stays in one place. Is there a simple way to do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-11T22:16:08.002Z updated=2024-07-11T22:16:08.002Z -->

Unfortunately, no. For a function to perform edits, it has to be wrapped under an Action. The closest thing you can do is to move your Action logic into code and add logging, and then set it up as a Function-backed Action

https://www.palantir.com/docs/foundry/action-types/function-actions-getting-started/
