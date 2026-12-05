---
title: "Migrate data connection syncs from generic JDBC source to MSSQL server or Oracle"
source_url: "https://community.palantir.com/t/2168"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "43511a854ca2e5f2a4e2858a6abed338d6e95674769079ab0c39717ee4090e47"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Migrate data connection syncs from generic JDBC source to MSSQL server or Oracle

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-10T22:58:01.624Z updated=2024-12-10T22:58:01.624Z -->

Hi

I have 100s of syncs on generic JDBC source connecting to Oracle and MSSQL server sources. i want to migrate them to Oracle\MSSQL source. is there a way to do it?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-12-11T17:08:16.696Z updated=2024-12-11T17:08:16.696Z -->

The easiest might be to migrate one (probably re-creating it) and scripting your way through it to make it scale.
