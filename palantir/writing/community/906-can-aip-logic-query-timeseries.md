---
title: "Can AIP Logic query timeseries?"
source_url: "https://community.palantir.com/t/906"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7489b52ed03bfa6e1b4785e410b0f54453b26d829e0b3120a239a5e1fac55394"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Can AIP Logic query timeseries?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-08-02T06:46:26.021Z updated=2024-08-02T06:46:26.021Z -->

I have an AIP Logic, which I’m giving access to some Ontology Objects. Those Objects have timeseries properties.

Can ask the AIP Logic to query those timeseries ? Can I prompt the AIP Logic for “sum of the last 7 days of ” and the AIP Logic will be able to query the timeseries property of this object instance ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-04T22:36:31.062Z updated=2024-08-04T22:36:31.062Z -->

This is theoretically possible but not recommended. Keep in mind that LLMs handle simple calculations very poorly, they are also non-deterministic. This means that the Logic function could make a mistake at two points in your request: querying objects from the last 7 days and summing the properties for all these objects.

Instead it is recommended that you use functions that can algorithmically process this. You can then pass this function in as a tool for the Logic function to use. (The function would filter for objects that are within the last 7 days of… and then sum the timeseries property).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-16T13:09:17.031Z updated=2024-09-16T13:09:17.031Z -->

Another option is to author a typescript function that does the timeseries query. [(link)](https://www.palantir.com/docs/foundry/time-series/time-series-in-functions/) and exposing it to Logic via the [Function Tool](https://www.palantir.com/docs/foundry/logic/getting-started/#use-llm)
