---
title: "Use time of last build in transform"
source_url: "https://community.palantir.com/t/3797"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "1fbc1b99a27ec3e7fdf5ac34a492fc2d41eca34873d1ab16ba93fd562b47d489"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Use time of last build in transform

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-06T20:43:37.966Z updated=2025-05-06T20:43:37.966Z -->

I have an external transform that makes a call to an external system, and I want to structure that call to run a filter on the data that only pulls data since the last time my output dataset built. Is there a way to get the last successful build start time so I can use that in the transform API call? I don’t want to make an incremental dataset, as I want to use the transform to make other API calls based on the response of the first call, and then finally write some new rows to my dataset.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-07T02:40:00.990Z updated=2025-05-07T02:40:00.990Z -->

Do you want the last successful Foundry build start time, or do you want the time at which the most recent external filter call was done? Those are subtly different. I would expect the latter given it ensures the filtered time range in the next build is between the last time the external system was queried and the current time. A few options for handling that timestamp in a stateful manner in external transforms:

- [Use incremental processing to store a “state” file with the latest query timestamp in your external transform](https://www.palantir.com/docs/foundry/data-connection/external-transforms#incremental-processing). After saving that timestamp in a file in the output, read it back into the transform by reading the output and use it for the next set of API calls.

- Store the time of last build in the output dataset as a column. Use [incremental transforms](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference/#reading-data-from-the-previous-run-valid-combinations) to access the `current` output and read the value in the column by collecting the value in that column. Use that value as part of your filter in the external call, then write the new rows to the dataset.

To write to the output, if you only want to add new rows to the output, you should be able to use an [output write mode](https://www.palantir.com/docs/foundry/transforms-python/incremental-reference/#incrementaltransformoutput) of `modify`. Either way, you’ll probably want to use an Incremental Transform to have access to more flexibility to read state from the prior output and control how you are writing / overwriting data as needed.
