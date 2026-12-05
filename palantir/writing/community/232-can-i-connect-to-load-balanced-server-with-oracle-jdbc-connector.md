---
title: "Can I Connect to Load Balanced Server with Oracle JDBC Connector?"
source_url: "https://community.palantir.com/t/232"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c74280be62b184a8549cd597052bf5c7c9cc5d551868da9bad009469b048f8d6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I Connect to Load Balanced Server with Oracle JDBC Connector?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-15T13:58:01.193Z updated=2024-05-16T18:35:22.633Z -->

A question from a POC:

Are there options/triggers/parameters we can use to allow Load Balanced servers for Oracle JDBC connector? For now, we’re connecting individually, I didn’t see anything in the documentation providing more detail but figured it’s worth an ask!

Some additional context is they have two load balanced servers and are mostly interested in being able to “hot-swap” between the two if there’s a disruption on one with a single connection rather than having separate connections.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-24T13:58:20.251Z updated=2024-05-24T13:58:20.251Z -->

Hi [user],

If your database supports transparent load balancing, you can use the JDBC protocol source with the appropriate driver and freely set whatever parameters you need to enable load balancing. You can also configure multiple egress policies on the source if you’re on a direct connection.

If your database doesn’t support transparent load balancing and you need to manually balance requests across different instances (with different JDBC URLs), then this is not something a data connection sync supports. You can write an external transform for this logic.

If this doesn’t answer your question, could you please provide more information about your load-balanced setup?
