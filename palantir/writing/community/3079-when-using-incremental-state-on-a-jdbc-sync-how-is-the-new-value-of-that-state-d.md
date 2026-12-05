---
title: "When using incremental state on a JDBC sync, how is the new value of that state determined?"
source_url: "https://community.palantir.com/t/3079"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fc421e26d0e9ad105e6d9636aa8eb47f39c7d4c5110b7fddf835823fb6746355"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# When using incremental state on a JDBC sync, how is the new value of that state determined?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-06T13:06:51.021Z updated=2025-03-06T13:07:23.685Z -->

Is it:

- The largest value present in the specified column anywhere in the table?

- The largest value present in that column *which was ingested during the previous run*?

- Something else?

Context is that I’ve got a query that pulls in rows from the source system, `where last_update_timestamp > ?` . However the table is large and the `update_timestamp` column has no index so this query is very slow.

I’m hoping I can batch my initial ingest such that each run is limited to only pull in a single month of data at a time. I’ll run it a few dozen times to get hold of the full historical data, and then once it’s caught up to today then I can swap it back to normal incremental behaviour.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-03-06T13:52:02.091Z updated=2025-03-06T13:52:02.091Z -->

Hi,

[As explained in our docs](https://www.palantir.com/docs/foundry/data-connection/optimize-jdbc-syncs#incremental-syncs) the behavior is such that after an incremental run, the new value of the incremental state is the largest value that was present during that run.

> In any subsequent run, the wildcard will be replaced with the **maximum synced value** of the incremental column from the previous run.

That means, if you apply a filter in your SQL query with a max value on that same incremental column, the value of the incremental state after the run will effectively be that max value.
