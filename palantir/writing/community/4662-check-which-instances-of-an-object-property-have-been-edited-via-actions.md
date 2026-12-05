---
title: "Check which instances of an object property have been edited via actions"
source_url: "https://community.palantir.com/t/4662"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ebc5309444fe02b8e51239b3f5cbf3c507ad4b23522046f582237ad33b50fac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Check which instances of an object property have been edited via actions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-01T16:37:40.902Z updated=2025-08-01T16:45:14.822Z -->

I want to revert a property to being uneditable and add any edits that have been made to the upstream datasource. I’d like to know which properties have been edited to avoid having to copy the entire column: there will be a very small number of edits as this action was added in error.

My current idea is to materialise the object type and then use contour against backing data, but feel like there might be a nicer method

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-01T20:37:14.736Z updated=2025-08-01T20:37:14.736Z -->

Ah yeah sorry, I want to *keep* the edits, but have them be fed into the datasource i.e. not lost. We basically had someone set up an action for something that should be edited prior to the ontology and don’t want to lose the data that has been input
