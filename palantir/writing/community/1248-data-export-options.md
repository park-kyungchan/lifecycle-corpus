---
title: "Data export options"
source_url: "https://community.palantir.com/t/1248"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "00abdbadc4c7001faea684747035eac5b7d7489176d22c42fb5bd65df570d00e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Data export options

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-09T13:08:57.007Z updated=2024-09-09T13:08:57.007Z -->

I need to set up a system to load data to a target environment, and have 2 options, would like to know if either/both are viable, and if someone has done this or has a guide on how to get it started:

- 

Loading a ODBC driver into an agent for the load (Is it possible to get it signed / how to get it signed ? *Note: it is not a jar file)

- 

Doing a SQL Write through a external transform. Is it possible to do that by interacting with a JDBC driver?

Background:

- Tried doing the load through a JDBC driver, but it fails because of a mismatch of the JDBC SQL query. Client suggested maybe ODBC is ideal for the load, or a custom SQL statement

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-10T10:29:41.125Z updated=2024-09-10T10:29:41.125Z -->

export! I am able to ingest from this source but not export to it
