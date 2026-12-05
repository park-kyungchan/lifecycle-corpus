---
title: "How to delete/unregister AIP logic functions"
source_url: "https://community.palantir.com/t/669"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d54135b1b4fd1ab47645e71b55d44364e617b49da6a14a7b861c68d37df5f0bc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to delete/unregister AIP logic functions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T13:48:27.997Z updated=2024-07-09T13:48:27.997Z -->

It seems like there is no way in UI to delete AIP logic function (similar to the Delete Function button in code repository for FoO), but is there at least a way to do it through an API call?

A lot of people in our organization are playing with AIP logic, leaving behind a lot of test/sandbox instances which clutters our Foundry instance.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-10T11:34:24.370Z updated=2024-07-10T11:34:24.370Z -->

Currently there is no interactive way to do so, but one can hit the REST endpoint with a DELETE to `${FOUNDRY_URL}/function-registry/api/functions/${rid}`, where rid is the function rid in the format “ri.function-registry.main.function.${uuid}”, which can be found in Ontology Manager->Functions section.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-11T11:24:17.443Z updated=2024-10-11T11:24:17.443Z -->

Update on this, we have recently added a way to un-publish AIP Logic functions:

Just head to publish settings and in the “Function configuration” you will have the option to change the function visibility (so it no longer shows up in function pickers in the rest of the platform) or to delete the published function.
