---
title: "Active Sessions via Data Connection"
source_url: "https://community.palantir.com/t/968"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b485412568d53cc92a53cd65806a3fd5d55cce7dacc7839d44745ec683352be1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Active Sessions via Data Connection

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-08T15:42:19.256Z updated=2024-08-08T15:42:19.256Z -->

How does data connection work as far as keeping connections alive? Temp tables persist in HANA so long as the session is active, they get automatically deleted when you disconnect. When does data connection disconnect you from a table, if at all?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-08T17:44:51.198Z updated=2024-08-08T17:44:51.198Z -->

Hi @user,

This is an implementation detail of the data connection sync/export and should not be relied upon while designing your data pipeline.

Generally, a sync/extract will maintain a session/connection throughout its duration. However, if a job opens multiple connections to perform parallel uploads/downloads or if it loses a connection and attempts to reconnect, this may not hold true.

Could you share details of what you’re trying to achieve and what source type/capability you’re using?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-08T18:09:32.754Z updated=2024-08-08T18:09:32.754Z -->

Thanks Jivitesh! The main goal to understand is that we have a connection to HANA, where if we have a Temp table available we can connect to it and ingest it. That said, my understanding is if we stop connecting to that table it goes inactive and the table will disappear. My question is essentially how the data connection works in this case so we know how long the Temp table will persist
