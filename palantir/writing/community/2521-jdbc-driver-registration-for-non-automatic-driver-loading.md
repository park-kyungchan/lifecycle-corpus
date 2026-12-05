---
title: "JDBC Driver Registration for non-automatic Driver Loading"
source_url: "https://community.palantir.com/t/2521"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c3e0a87ee5964d21f814151dbc5080d1d7bd81da4bd696fb56fb659a3c894406"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# JDBC Driver Registration for non-automatic Driver Loading

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-13T15:17:44.274Z updated=2025-01-13T15:17:44.274Z -->

Hi, we are using a custom jdbc driver (jt400) and having some issues. Given that it is an older driver, we want to make sure we are registering the driver before initiating a connection with `Class.forName("com.ibm.as400.access.AS400JDBCDriver");` I would imagine we are, but can we get confirmation that we register drivers that are not subject to automatic driver loading?
