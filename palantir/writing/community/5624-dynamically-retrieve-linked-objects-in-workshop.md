---
title: "Dynamically Retrieve Linked Objects in workshop"
source_url: "https://community.palantir.com/t/5624"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2631d4559bfbad25379d73be0f6867044a68bc5ec734a3609d537a427f90b21b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Dynamically Retrieve Linked Objects in workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-12-05T21:21:15.575Z updated=2025-12-05T21:21:15.575Z -->

I have a workshop that enables users to open a tax form (1040X) and look at all the info about it. When submitting this tax form the taxpayer can also submit supplemental forms. I need some way to show a list of all the supplemental forms linked to the base form (1040X). Usually I would just make an object list and union the different linked objects. Unfortunately there is a very large number of supplemental forms, many of which are not ontologized yet. Ideally I would like some way to get a list of “all linked objects” to put in an object list. This would ensure that as new form types are ontologized/linked to the 1040X, the workshop would display these forms. I dont need any fancy display for these objects, just a list of the properties is fine. Are there any good approaches to dynamically retrieving all linked objects and putting them into some sort of visualization?
