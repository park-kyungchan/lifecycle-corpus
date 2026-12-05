---
title: "Dataset Health Check for Freshness AND Content"
source_url: "https://community.palantir.com/t/2099"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ef39a0ce642902e7b851142911d4fa6dac65aae44c86ca651cb6550f101be3b2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Dataset Health Check for Freshness AND Content

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-04T22:29:56.800Z updated=2024-12-04T22:29:56.800Z -->

Hi,

Is there a way for me to create a health check that checks for the freshness of a specific value? I would like to be able to alert when an incremental dataset hasn’t seen a new row appended with a specific value in a column within a specified time frame.

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-06T16:39:32.886Z updated=2024-12-06T16:41:45.015Z -->

> Is there a way for me to create a health check that checks for the freshness of a specific value? I would like to be able to alert when an incremental dataset hasn’t seen a new row appended with a specific value in a column within a specified time frame.

Hello. The Data Freshness health check takes a time column in your data that represents the creation time of the row. This will check that the maximum value in this column is no more than a configured amount greater than the time of the most recent transaction.

https://www.palantir.com/docs/foundry/data-health/checks-reference/#data-freshness

For more granular control, you could create a temporary column containing the current Timestamp, then use Data Expectations to compare the value of your target column against the temporary column:

https://www.palantir.com/docs/foundry/transforms-python/data-expectations-reference/

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-11T22:16:08.240Z updated=2024-12-11T22:16:08.240Z -->

Gotcha, thanks! That makes sense. Do you think we could use a conditional check (https://www.palantir.com/docs/foundry/transforms-python/data-expectations-reference#conditional) here too?

Suppose we had two columns, one containing a piece of data and another with a timestamp. I’d like to be able to monitor that there exists at least one row in the last X minutes/hours/days (using the timestamp column) where the data column’s value matches a specific pattern.
