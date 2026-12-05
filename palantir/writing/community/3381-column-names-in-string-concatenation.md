---
title: "Column names in string concatenation"
source_url: "https://community.palantir.com/t/3381"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "df54265213820b8c1d2ae9548a59aec37be119c5dcea1169ba054242826b78f6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (7 of 8 regular posts); usernames omitted."
---
# Column names in string concatenation

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-02T21:09:16.222Z updated=2025-04-02T21:09:16.222Z -->

Is there a way to use column names in a string concatenation?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-02T21:18:08.189Z updated=2025-04-02T21:18:08.189Z -->

Hi! Does using a constant for string concatenation satisfy your use case?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-04-02T21:33:37.847Z updated=2025-04-02T21:33:37.847Z -->

I’d like to be able to pull the column name down as a string to concatenate with row values. Essentially trying to fill in a matrix that is required to populate SeriesIDs for Time Series syncs that back time series properties in the ontology.

Let’s say I have sensors for temperature and humidity across several locations. I need to fill in the below table to back my “Location” object with several time series syncs:

| location | temperature | humidity |
| --- | --- | --- |
| A | temperature_a | humidity_a |
| B | temperature_b | humidity_b |
| C | temperature_c | humidity_c |

Where the values in the temperature and humidity columns are the SeriesIDs that point to the respective time series sync.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-03T16:39:06.193Z updated=2025-04-03T16:39:06.193Z -->

Sorry, I am having some trouble visualizing - is `temperature_a` literally the exact string “temperature_a” or is it a temperature that has “a” appended?

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-04-04T15:45:34.806Z updated=2025-04-04T15:45:34.806Z -->

Ah gotcha, then the string concatenate operation seems highly suitable! You can pass in the literal string “temperature_” as the first value and then the column `location` as the second argument, which will give you the output you described. Similar for “humidity”.

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2025-04-04T16:15:41.445Z updated=2025-04-04T16:15:41.445Z -->

We would really benefit from a programmatic way to pull the column names down into the string concatenation though. At 2 columns, manual mapping is fine, but we will be dealing with 100s of columns that are each mapping to sensor readings.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2025-04-04T17:57:58.971Z updated=2025-04-04T17:57:58.971Z -->

You can write a UDF to transform your columns!
