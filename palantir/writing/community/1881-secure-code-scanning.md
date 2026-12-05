---
title: "Secure Code Scanning"
source_url: "https://community.palantir.com/t/1881"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d3d51f352de3999af799ba25b2fcc6d98fe9cc5f63230fe1cd5e1f3c72438eac"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Secure Code Scanning

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-14T21:21:45.854Z updated=2024-11-14T21:21:45.854Z -->

Hi, I was wondering if anyone has implemented anything for secure code scanning? (i.e. scanning code written in the platform, using tools like code repositories, to scan for sensitive things like keys, passwords etc).

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T18:25:52.912Z updated=2024-11-15T18:25:52.912Z -->

If you can persist the code that needs to get scanned into a dataset, then you can use [Sensitive Data Scanner](https://www.palantir.com/docs/foundry/sensitive-data-scanner/overview/) to run ad-hoc or automated scans for various types of sensitive data found in the code.

For example, Sensitive Data Scanner ships with a [built-in “Match Condition”](https://www.palantir.com/docs/foundry/sensitive-data-scanner/create-match-conditions/#built-in-match-conditions) to match JSON Web Tokens, and you can further customize that Match Condition or write your own completely [custom Match Conditions](https://www.palantir.com/docs/foundry/sensitive-data-scanner/create-match-conditions/#create-custom-match-conditions) for other types of sensitive data, like known insecure passwords, a specific key you’re looking for, etc.
