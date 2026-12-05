---
title: "Transaction Type Support by Data Connection Type"
source_url: "https://community.palantir.com/t/2883"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8b397d3447406c4db872cdbe55fb7e000d2f2ba2877bc49a6e041f4bde60c377"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Transaction Type Support by Data Connection Type

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-13T19:17:07.061Z updated=2025-02-13T19:17:07.061Z -->

Hi there! Is there any additional context for whether `update` is supported for different data connections?

I have a JDBC Databricks connection, and the screenshot shows that `update` isn’t supported.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1989d7c95d9eca1e4fb5b170fc867ec7bb8ecb2f_2_690x360.png)image720×376 39.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1989d7c95d9eca1e4fb5b170fc867ec7bb8ecb2f.png)

From the docs, I can find some information but not specific to support by data connection type:

- [file syncs](https://www.palantir.com/docs/foundry/data-connection/set-up-sync/#file-batch-sync-example)

- [transaction types](https://www.palantir.com/docs/foundry/data-integration/datasets#transactions)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-19T22:39:25.233Z updated=2025-02-19T22:41:39.502Z -->

It looks like update txns don’t make sense on table-based syncs since the parquet files are unique. So update txns should behave effectively as if it were an append txn.

In our case, updated data will be added via append, then de-duplicated downstream of the sync by keeping the latest “record_created” time.
