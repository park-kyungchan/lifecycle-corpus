---
title: "When is the @Edits() decorator required for OntologyEditFunctions?"
source_url: "https://community.palantir.com/t/355"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ffe1350b83372872e8916239426dd6860bc9950dfc89f9cdc2aa17d40fdd2f36"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# When is the @Edits() decorator required for OntologyEditFunctions?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-05T12:12:55.574Z updated=2024-06-05T12:12:55.574Z -->

I have a number of OntologyEditFunctions that each edit a number of objects. These currently don’t have the “@Edits” decorator but are used in actions which are working as expected.

When is it required to add the “@Edits” decorator to an OntologyEditsFunctions? When it isn’t required, what benefits are there to using the decorator?
