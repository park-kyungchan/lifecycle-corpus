---
title: "Snowflake data connection error for mismatch with view definition"
source_url: "https://community.palantir.com/t/3167"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ae69656bfb02b1480da78f25dc274cc3ef76352a5a199fd917a8b192f37cd3a7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 7 regular posts); usernames omitted."
---
# Snowflake data connection error for mismatch with view definition

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-14T18:50:50.493Z updated=2025-03-14T18:50:50.493Z -->

Getting an error when connecting to snowflake. this was working before and I believe we didn’t change anything so wondering if it is some change made on the source system that we need to fix or if it’s something I can fix.

```
java.lang.RuntimeException: java.lang.Throwable: java.util.concurrent.ExecutionException: net.snowflake.client.jdbc.SnowflakeSQLException: SQL compilation error: View columns mismatch with view definition for view 'TABLENAME' at line 1, position 14, please re-create the view

```

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-03-14T20:30:13.050Z updated=2025-03-14T20:30:13.050Z -->

nope not able to see preview either

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-03-14T20:59:42.704Z updated=2025-03-14T20:59:42.704Z -->

Still getting the same error

The explorer command failed to run:

java.lang.Throwable:RemoteException: INVALID_ARGUMENT (MagritteExplorer:SqlError) with instance ID 95998048-4a36-49fa-8836-c6c29907c015: {reason=SQL compilation error: View columns mismatch with view definition for view ‘TABLE NAME’ at line 1, position 14, please re-create the view, originalErrorInstanceId=78df08ed-6a42-48cd-bff7-4cd3486c127d, stacktrace=com.palantir.magritte.explorer.jdbc.MagritteExplorerErrors.sqlError(MagritteExplorerErrors.java:25)

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2025-03-19T10:39:19.606Z updated=2025-03-19T10:40:44.717Z -->

Hi @user

Double-tapping @user’s suggestion: can you confirm that **from within Snowflake**,  when you navigate to the View, you can preview it?

Most likely hypothesis here is that the tables used behind the View have changed, and as a result the query that is creating the View is failing - similar to the behavior described here https://stackoverflow.com/questions/68038013/snowflake-sql-compilation-error-view-definition-declared-but-view-query-produce

If that’s confirmed, you need to fix the View query on Snowflake side before being able to re-ingest it from Foundry
