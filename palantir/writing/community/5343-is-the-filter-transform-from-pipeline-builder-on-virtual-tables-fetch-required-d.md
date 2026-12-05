---
title: "Is the filter transform from pipeline builder on virtual tables fetch required data only or does it read all the data?"
source_url: "https://community.palantir.com/t/5343"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d917ed5fc6eeede8abe1bf6ed51922f838edcb2ae8c7ecda6529b075369ac9a5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is the filter transform from pipeline builder on virtual tables fetch required data only or does it read all the data?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-29T02:37:47.244Z updated=2025-10-29T02:46:16.576Z -->

Hi, Is pipeline builder’s `filter rows` transform on virtual table automatically converted to the query condition and fetch required data only? Or will it try to fetch all the data and filter in the spark?

We are using databricks virtual table.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-29T09:37:55.980Z updated=2025-10-29T09:37:55.980Z -->

Hey! For databricks tables this depends on if you have external access enabled.

See: https://www.palantir.com/docs/foundry/available-connectors/databricks#external-access-to-storage-locations-virtual-tables-only

If external access is enabled, we delegate to delta/iceberg spark connectors which will attempt to do file pruning based off of metadata. If the data is partitioned correctly, this can lead to less data being fetched.

If external access is disabled, we rely on databricks JDBC which should push down filters.
