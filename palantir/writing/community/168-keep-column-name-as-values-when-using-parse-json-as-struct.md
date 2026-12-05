---
title: "Keep column name as values when using \"parse json as struct\""
source_url: "https://community.palantir.com/t/168"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3d734c5a65fb908b7a9b891f41e7778c30ee9d59f4056cbfbf253dac5849a0d8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Keep column name as values when using "parse json as struct"

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-29T17:19:03.461Z updated=2024-04-29T17:19:03.461Z -->

I want to convert strings like

```
"{"id":{"value":"12345","timestamp":"2024-04-29T15:46:00.140Z"},
"id2":{"value":"ABCDE","timestamp":"2024-04-29T15:46:00.140Z"},
"id3":{"value":"","timestamp":""}}"

```

into

```
"{"id":{"value":"12345","timestamp":"2024-04-29T15:46:00.140Z"},
"id2":{"value":"ABCDE","timestamp":"2024-04-29T15:46:00.140Z"}}"

```

getting rid of all instances where value and timestamp is empty.

To do this, I am parsing the json as struct and trying to remove all null values.

Is there a way to keep id and id2 as a value so I can construct the final output or is there a better way to do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-29T17:31:18.223Z updated=2024-04-29T17:33:36.435Z -->

Two follow up questions:

```
"{"id":{"value":"12345","timestamp":"2024-04-29T15:46:00.140Z"},
"id2":{"value":"ABCDE","timestamp":"2024-04-29T15:46:00.140Z"},
"id3":{"value":"","timestamp":""}}"

```

Is the value above the value for one row?

Is there any way you can process the data before it goes into a json format or is this the structure of the raw data?

Initial thoughts: Could you use regex to find the instances where the value and timestamp are empty and replace the entire row with an empty string?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-29T17:39:44.083Z updated=2024-04-29T17:39:44.083Z -->

This is the raw format but regex would probably work! Thank you!
