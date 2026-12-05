---
title: "Repetitive incremental syncs for a single very large dataset"
source_url: "https://community.palantir.com/t/4876"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "eea3244bf58de9aaa7535128ceab789515d32e5e4d61b3f2eb7cdc5b68708e0a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Repetitive incremental syncs for a single very large dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-27T08:59:37.042Z updated=2025-08-27T09:12:30.027Z -->

Based on these /docs/foundry/data-connection/optimize-jdbc-syncs#incremental-syncs docs, i understand an incremental sync works by setting an APPEND transaction on a dataset and pulling data from an underlying data source using a column with a monotonically increasing property.

suppose the column i use for the monotonically increasing property is “modified on” which is the timestamp of when a row was last modified, and suppose my table is NOT sorted by this property, i.e. my most recently modified row might be in the middle of the dataset somewhere (because the rows are mutable)

In this case, if i am starting a new incremental sync on a data source,  i have never pulled from before, w/ 10M rows, and have each sync query limited to 100K rows, is there a chance that i will not catch all the rows if there is a value in my first 100k for “modified on” which is bigger than the remaining 9.9M rows’ “modified on” values?

Would a solution  be to manually add a sort by on the sql query that backs the incremental sync (/docs/foundry/available-connectors/custom-jdbc-sources#incremental-jdbc-syncs)?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-27T11:40:43.297Z updated=2025-08-27T11:41:06.171Z -->

Thank you for the reply @user !

Nice ideas ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14) , the kicker is that we are going via an agent with limited RAM and this is a custom connector which materialises data being pulled causing RAM utilisation to be proportional to data volume being synched ; hence we cannot snapshot. Incremental with limit requiring many syncs is not optimal but with schedules this is manageable - ORDER_BY w/ LIMIT helps.
