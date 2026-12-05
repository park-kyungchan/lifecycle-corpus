---
title: "Show warning to user in ontology edit function"
source_url: "https://community.palantir.com/t/1607"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "425d0f65125e3afaf21c1dcb14179819dfc0cf5ad5eb50354617785557fc9955"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Show warning to user in ontology edit function

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-22T14:10:54.059Z updated=2024-10-22T14:10:54.059Z -->

I want to show users a warning when certain side effects fail in an object edit, but not stop the edits themselves applying. Something like [UserFacingError](https://www.palantir.com/docs/foundry/functions/user-facing-error/) but a nonblocking warning or message instead.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-24T12:18:40.993Z updated=2024-10-24T12:18:40.993Z -->

There is no first-class way at the moment to return both a value and apply ontology edits within a Function.

A workaround could involve writing values to an ontology object to indicate that some side effects have failed to apply, and using that object to highlight useful information to the user.
