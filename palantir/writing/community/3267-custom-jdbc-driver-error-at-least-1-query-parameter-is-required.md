---
title: "Custom JDBC Driver Error - \"At least 1 query parameter is required\""
source_url: "https://community.palantir.com/t/3267"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2c7a713693a84a0a238cbe24aadd1120fa5a0c021baf6623b8237a826c1118f9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Custom JDBC Driver Error - "At least 1 query parameter is required"

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-24T05:07:01.585Z updated=2025-03-24T05:07:01.585Z -->

Hello Team,

I am seeing the following error in an incremental JDBC sync with a custom driver (Cloudera JDBC Driver):

`message=At least 1 query parameter is required: {parameterCount=0}`

On a sync of the form:

```
SELECT *, CAST(time_string as TIMESTAMP) AS time_ts 
FROM my.table a 
WHERE a.time_string > "?"

```

Where the incremental column is `time_ts` . If I do not wrap the ‘?’ in quotes, I get an `Encountered: unexpected character` error.

Does this mean that the custom JDBC driver doesn’t understand how to use the parameter referenced in the “?” ? If so, would the driver code need to be altered for this incremental sync to work?
