---
title: "Greenplum Incremental '?' placeholder not working"
source_url: "https://community.palantir.com/t/1601"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6aef35863a81d13707e0855c5ce8b0fa9580ad589d7f7f15133b4e778e795db8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Greenplum Incremental '?' placeholder not working

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-22T00:52:47.507Z updated=2024-10-22T00:53:10.773Z -->

Using `?` for incremental syncs for Greenplum seem to be broken.

![:information_source:](https://emoji.discourse-cdn.com/apple/information_source.png?v=12) The query:

```
SELECT * FROM "my"."dataset" WHERE last_update_time > ?

```

![:warning:](https://emoji.discourse-cdn.com/apple/warning.png?v=12) results in the 2 following errors (1 in exploration, 1 in sync):

```
ERROR IN EXPLORATION
-----------
ServiceException: INVALID_ARGUMENT (MagritteExplorer:SqlError): {reason=Parameter with index '0' is not specified, sqlState=HY000, vendorCode=0}
com.palantir.conjure.java.api.errors.ServiceException: ServiceException: INVALID_ARGUMENT (MagritteExplorer:SqlError): {reason=Parameter with index '0' is not specified, sqlState=HY000, vendorCode=0}

ERROR WHEN RUNNING SYNC
----------
java.sql.SQLException: Server error [SQL state: 22007]: invalid input syntax for type timestamp: "?" (Character 92)

```

I have tried the same sync with a real timestamp instead of the `?` operator, and it runs fine.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-22T09:14:24.431Z updated=2024-10-22T09:14:24.431Z -->

**Fixed - User Error**

The fix was to explicitly enable the Incremental option in the top-right.

[![Screenshot 2024-10-22 at 6.13.54 PM](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0f6c1537280783e25622cfca1cbc19bf733d1342_2_690x152.png)Screenshot 2024-10-22 at 6.13.54 PM1504×332 22.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0f6c1537280783e25622cfca1cbc19bf733d1342.png)
