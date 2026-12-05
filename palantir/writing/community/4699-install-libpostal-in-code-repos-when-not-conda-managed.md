---
title: "Install Libpostal in Code Repos when not conda managed"
source_url: "https://community.palantir.com/t/4699"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8cdb953e2f87c60db3f1d4d0d522bdfb8758cf82a1cbdad1426bc35c5086000f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Install Libpostal in Code Repos when not conda managed

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-05T21:22:09.363Z updated=2025-08-05T21:22:09.363Z -->

How can I install and use Libpostal in Code Repos? It requires access to a non-conda managed C Binary so I’m not sure how to get that setup.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-11T15:58:10.324Z updated=2025-08-11T18:19:23.300Z -->

The GitHub suggests downloading the C binaries with apt-get. If I download the conda libraries postal and libpostal, it seems to work in preview but not in build for some reason. Code is below with a picture of the library setup and the error when building:

```
    from postal import _expand
SystemError: initialization of _expand raised unreported exception

```

```
@lightweight@transform(out=Output(“...../postal”))def compute(out):address = “123 main st, Springfield, USA”expanded_addresses = expand_address(address)df = pl.DataFrame({“expanded_address”: expanded_addresses})out.write_table(df)

```

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/2/2dcea19fd1b2dbf30f972a67d4da3945c855cc5a.png)image610×366 10.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/2dcea19fd1b2dbf30f972a67d4da3945c855cc5a.png)
