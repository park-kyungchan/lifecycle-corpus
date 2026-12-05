---
title: "Dynamic Columns in a Workshop"
source_url: "https://community.palantir.com/t/430"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9dce584b1c0cd50395eed6a331b598bf69ed54ba1d6aa2db35b774a1e8393aef"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dynamic Columns in a Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-13T15:08:11.470Z updated=2024-06-13T15:11:25.237Z -->

Is there a way to define a dynamic name for a column name in an Object Table in workshop? I’m wondering if function-backed columns would potentially be the path here? The goal would be that rather than having a property displayed as quantity_current, quantity_last_year, quantity_yearminus2, we would instead display quantity_2024, quantity_2023, quantity_2022. Ideally without having the need to manually change the static title every year as the underlying data will always be reported in current, last, yearminus2. Essentially looking for a way to do something like this::

property is named quantity_<DATEPART(‘year’, TODAY())> with the datepart and Today functions running and finding the yar of the current date. And the other columns would be quantity_<DatePart(‘year’),Today())-1>  etc. With DatePART and TODAY firing to keep the property names current.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-14T14:27:53.427Z updated=2024-06-14T14:27:53.427Z -->

I don’t think this is currently possible using object table. You may be able to get what you need out of a pivot table, though?

AFAIK, column names in object table are defined by the config stored in the Workshop json and do not depend on any information loaded from the ontology.

This is why you have to define an output interface type for functions that return multiple columns, so that you can configure the columns on object table without needing to run the function.
