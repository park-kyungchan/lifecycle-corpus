---
title: "How can I live Explore/Query a MS SQL DB"
source_url: "https://community.palantir.com/t/1720"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4538733692e44fc29bb1d872617e91e74da141fbe3040c2001e33673ec3a9261"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 5 regular posts); usernames omitted."
---
# How can I live Explore/Query a MS SQL DB

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-31T16:41:33.804Z updated=2024-10-31T16:44:46.829Z -->

Can I write SQL code for Data Connector “Explore source”?

I would like to query a database on a more generic way. In this example I am looking to get any tables with references to BLOBs and ideally find out if there are any BLOBs that are actually store in the database and if there are any references to BLOBs in a external BLOB Storage.

Using the “Explore source” I currently have to manually go through each table and and look for table names etc. **Is there a smarter/faster way to do it?**

**Background**

- I can’t get access to any database documentation.

- I have a Data Connector (Microsoft SQL Server) to a database which has hundreds of tables with very undescriptive names.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/f6fe87fa3e976bf30709d2982d30bf3586471ba1.png)image335×110 2.13 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f6fe87fa3e976bf30709d2982d30bf3586471ba1.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-31T16:54:58.538Z updated=2024-10-31T16:54:58.538Z -->

I think I have a way forward.

Basically pulling in the “sys” tables for “types” ("sys.“types”) and then filtering to `image` and `varbinary` which are the SQL was of storing BLOBs in SQL dbs.

And then I get the sys tables for “sys”.“all_columns” and tables so I can get all the tables with columns that are BLOB types.

Will update on progres…

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-10-31T18:34:18.468Z updated=2024-10-31T18:34:18.468Z -->

You can preview any SQL statement by creating a Sync and writing SQL there and seeing what is displayed in the preview at the bottom of the screen. Or are you referring to something else ?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-10-31T18:47:07.176Z updated=2024-10-31T18:47:07.176Z -->

I have a solution.

What I first wanted to do is to explore the whole DB using SQL. I know you can do SQL for a specific dataset (cool!).

I ingested the sys tables and from that could get tables that contain columns of types image or varbinary which are attachments. So solved!
