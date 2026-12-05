---
title: "How can I find all datasets with a particular security marking?"
source_url: "https://community.palantir.com/t/3454"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2a578123738dc57a9f90c50a6bed1fe8a9d67b46a7ae49a8ee084638bd84e93a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# How can I find all datasets with a particular security marking?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-09T03:35:06.516Z updated=2025-04-09T03:35:06.516Z -->

When attempting to audit the usage of a marking, is there a way through the UI or through APIs to identify all datasets (to which I have view+ permissions) that have a particular marking?

The Access Graph view gives the ability to view all projects with a particular marking but not datasets.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-09T05:09:22.407Z updated=2025-04-09T05:09:22.407Z -->

I’m not aware of public documentation, but you can do this with the “MarkingFilter” search filter in the Compass search API endpoint.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-05-07T21:36:51.366Z updated=2025-05-07T21:36:51.366Z -->

```
curl -H "Authorization: Bearer $TOKEN" -H "Content-type: application/json"  \
  "https://$HOSTNAME/compass/api/search?includeOperations=false&limit=10" \
  -d '{"text": "<search query>", "filter": {"and": [{"marking": "<marking ID>"}, {"inPath": "/"}]}}'

```
