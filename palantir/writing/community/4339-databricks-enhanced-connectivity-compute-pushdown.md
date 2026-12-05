---
title: "Databricks enhanced connectivity & compute pushdown"
source_url: "https://community.palantir.com/t/4339"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4aff69d87d6b9dc930c507f886c77840a575817fa74d2ac1a5ec28639d266d22"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Databricks enhanced connectivity & compute pushdown

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-27T08:33:54.750Z updated=2025-06-27T08:33:54.750Z -->

Hi all, wanted to share [our recent announcement](https://www.palantir.com/docs/foundry/announcements/2025-06/#databricks-enhanced-connectivity-and-compute-pushdown-now-available) about improvements to Databricks connectivity and call out a few features that might be of interest to the community:

- **New unified Databricks connector**. We now support connecting via both JDBC and Spark to Databricks tables via the [Databricks connector](https://www.palantir.com/docs/foundry/available-connectors/databricks#databricks). In particular, it is now possible to establish Spark-based connectivity to underlying storage locations using vended credentials from Unity Catalog. This removes the previous need to set up multiple connectors and credentials to Databricks and the underlying storage locations separately.

- **Compute pushdown for Python transforms** . You can now [push down compute](https://www.palantir.com/docs/foundry/transforms-python/tables-databricks) from Foundry Python transforms to Databricks, allowing you to orchestrate Databricks compute from Foundry, and include tables generated via Databricks compute as part of your scheduled Palantir pipelines and provenance graphs. The compute pushdown capability leverages [Databricks Connect ![:up_right_arrow:](https://emoji.discourse-cdn.com/apple/up_right_arrow.png?v=14)](https://docs.databricks.com/aws/en/dev-tools/databricks-connect) under the hood.

- **Bulk registration** of virtual tables is now available in Beta, in addition to auto-registration. This means you can browse Unity Catalog and [select multiple tables](https://www.palantir.com/docs/foundry/data-integration/virtual-tables#bulk-registration-beta) to register in the UI as an alternative to registering tables individually.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-06-22T08:57:26.191Z updated=2026-06-22T08:57:26.191Z -->

There is development work ongoing to bring Apache Iceberg tables into Foundry as alternatives to datasets (https://www.palantir.com/docs/foundry/data-integration/iceberg-tables/). Through this mechanism we expect to allow Databricks and Snowflake to have Foundry registered as an Iceberg catalog. This will leverage their support for Iceberg REST catalogs. There is some initial documentation on connecting Snowflake to Foundry’s Iceberg REST catalog (https://www.palantir.com/docs/foundry/iceberg/snowflake-iceberg-integration/).

We anticipate this being the mechanism by which we will support compute pushdown on top of data managed by Foundry. The idea is you will be able to mix-and-match virtual tables or Foundry-managed Iceberg tables as inputs or outputs to Transforms that leverage pushdown compute.
