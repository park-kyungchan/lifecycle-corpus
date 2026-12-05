---
title: "Get the first and last timestamp of a timeseries in Workshop"
source_url: "https://community.palantir.com/t/5610"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "67f85acf733689b5e7813fd9339d88e53a912c9d00a03fc8e73370fac342464d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Get the first and last timestamp of a timeseries in Workshop

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-12-04T14:52:21.565Z updated=2025-12-04T14:52:21.565Z -->

In Workshop, I need to have a variable that contains the “first timestamp” of a timeseries’s data point. Same for the last timestamp.

How can I get this first/last timestamp of a timeseries ? I can get the value, but not the timestamp itself, directly in variables in Workshop.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-12-04T14:53:13.900Z updated=2025-12-04T14:53:13.900Z -->

You need to write a function. Below is an example of the python code to do such data point extraction:

```
from functions.api import function, Timestamp
from ontology_sdk.ontology.objects import MyObject

@function
def get_start_ts_point(
    myobject: MyObject
) -> Timestamp:
    first_point = myobject.longitude_ts_seriesid.first_point()
    return first_point.time

@function
def get_last_ts_point(
    myobject: MyObject
) -> Timestamp:
    last_point = myobject.longitude_ts_seriesid.last_point()
    return last_point.time

```
