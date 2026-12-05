---
title: "Aggregation in v2 functions - includesNulls parameter"
source_url: "https://community.palantir.com/t/5336"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "10d71334f5a337c3fd8598c619698b57dc0fc014801ebd62cdf0f9477b7f8d2e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Aggregation in v2 functions - includesNulls parameter

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-10-28T13:25:51.132Z updated=2025-10-28T13:25:51.132Z -->

I’m using python function in a Code repository, to query and execute aggregation on my Ontology.

When I’m aggregating on a property, the default behavior is for nulls to be excluded from the aggregation.

The documentation of the v2 API on Objects indicates that there is a parameter to include nulls in those aggregation.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/ba8203008daf493c8aaf7e69d0ab83af89b78f24_2_690x475.png)image836×576 50.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/ba8203008daf493c8aaf7e69d0ab83af89b78f24.png)

See https://www.palantir.com/docs/foundry/api/v2/ontologies-v2-resources/ontology-objects/aggregate-objects

However, in code repository, even with a SDK generated in the latest version (2.x.0), it doesn’t look like this parameter is available.

```
from functions.api import function, Date, Integer, String
from datetime import timedelta
from typing import Optional
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Cars
from foundry_sdk_runtime.aggregations import (
    AggregateObjectsResponse,
    AggregateObjectsResponseItem,
    AggregationMetricResult
)
from functions.api import OntologyEdit

import logging
logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.DEBUG)

@function
def example_group_by_function() -> str:
    client = FoundryClient()

    Cars_counts: AggregateObjectsResponse = (
        client.ontology.objects.Cars
        .group_by(Cars.object_type.vehicle_id_number.exact()) ## << This doesn't have an "includeNullValues" parameter, but has "max_group_count"
        .count()
        .compute()
    )
    group_1: AggregateObjectsResponseItem = Cars_counts.data[0]

    logging.info("QUERY")
    logging.info(group_1.group)
    # Example output:
    # {"vehicleIdNumber": "group value"}

    logging.info(group_1.metrics)
    # Example output:
    # [AggregationMetricResult(name="count", value=100.0)]

    return "test"

```

Question: Is it expected that this parameter is not available in code repository directly ? Is there a way to use this “includeNullValues” ?
