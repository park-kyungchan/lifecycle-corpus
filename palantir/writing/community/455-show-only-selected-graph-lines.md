---
title: "Show only selected graph lines"
source_url: "https://community.palantir.com/t/455"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-18"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9a2bcf17a091aaee5edbc5462af999865fdfb44fa186a8f6336f1e78055c3346"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Show only selected graph lines

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-18T16:02:01.309Z updated=2024-06-18T16:02:01.309Z -->

Hi, I would like to allow my users to (multi-)select which lines they would like to see appear in a same graph. What is the best way to do that i Workshop?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-19T11:46:21.317Z updated=2024-06-19T11:51:03.611Z -->

The lines are across different object sets. A filter widget allows me to filter within a certain property of an object, I’d rather like to show or not show the objects altogether. Does that mean I need to add a constant column to all my objects “to_show: Yes” ? So the filter property is to_show → but then I would only have the Yes option. So it implies I’d need to use a string selector instead of a filter widget, with yes / no options, and have all my objects definition be filtered on the selected string of yes/no.

(1) Do you think this works? (2) is there a simpler way to do so?

Note also ideal solution desired is to have 1 string selector where I can multi-select the names of my lines (/object types)
