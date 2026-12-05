---
title: "Joining objects in ontology manager in workshop"
source_url: "https://community.palantir.com/t/2895"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b2f7e3ed36930f084c978876e9ccdef4f9262913cc502cc468e2f8da9f5e70de"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Joining objects in ontology manager in workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-14T10:34:16.548Z updated=2025-02-14T10:34:16.548Z -->

Hello, what is the best way to join objects and display the result in workshop?

My ontology manager has a “posts” object and a “response” object. I would like to create a display all the posts without responses in workshop. I understand this can be done via a function. But is there a simpler way to do this since this is a simpler query. New data will be added to this object which should be updated in the workshop. AIP assist recommended a variable transform but I could not join the two variables there. Thanks for the help!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-14T10:52:14.654Z updated=2025-02-14T10:52:14.654Z -->

I found the solution! You can add a “post” variable (object set) in workshop then filter on a link. Select when “post” IS NOT linked to a “response_id” which will select all posts with no response.
