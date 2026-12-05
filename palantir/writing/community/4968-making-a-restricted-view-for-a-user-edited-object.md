---
title: "Making a Restricted View for a User-Edited Object"
source_url: "https://community.palantir.com/t/4968"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7e5db73abf27ba8ee461917ab2c5df8fae375db6c0150733bfe45edde29a64f2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Making a Restricted View for a User-Edited Object

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-05T20:25:44.931Z updated=2025-09-05T20:25:44.931Z -->

What is the best way to make a restricted view of a backing dataset of a user-edited object? I was recommended making a column in the backing dataset and creating a new object type based off the restricted view dataset where all properties from the original object type are based off user-edits but one property that the restriction is based off is column-backed, wondering what the best practice is.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-09-15T12:55:19.475Z updated=2025-09-15T12:55:19.475Z -->

I think that makes sense, however as you noted, you will need the backing dataset to contain the columns that you want to use as part of the RV policy.

As such, you might find it easiest to create an empty dataset with just a schema (Usually, it is easiest to create these in pipeline builder by adding manual data and just adding the column names / types). Then map this dataset to your ontology instead of creating lots of edit only properties.
