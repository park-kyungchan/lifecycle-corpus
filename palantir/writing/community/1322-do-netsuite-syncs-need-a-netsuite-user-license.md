---
title: "Do NetSuite syncs need a NetSuite user license?"
source_url: "https://community.palantir.com/t/1322"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "26bea8b6c47a39b58452f75e94f38f440607c496623dda21eed040d80268f8f3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Do NetSuite syncs need a NetSuite user license?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-19T16:44:29.788Z updated=2024-09-19T16:44:29.788Z -->

Is it necessary to reserve a NetSuite license for use in Foundry? It looks as though we can just use the token authentication to ingest data, thus making it unnecessary to provide a NetSuite user account, but I’m not 100% sure this is the case.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-24T17:46:10.647Z updated=2024-09-24T17:46:10.647Z -->

Hi @user

Authentication depends on your connection method to NetSuite.

While NetSuite Analytics only supports username/password, NetSuite SuiteTalk and NetSuite SuiteQL indeed support token-based authentication (see [here](https://www.palantir.com/docs/foundry/available-connectors/netsuite-overview/)).

However, even with token-based authentication, permissions are controlled via a “role” with specific permissions that need to be assigned to a user. So, while you don’t explicitly need to create a “service user,” you will need to assign this role to an existing user. This user will then have the same permissions you want to grant Foundry, which may not always be the desired setup.

Best

Barth
