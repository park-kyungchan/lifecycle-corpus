---
title: "Documentation | Virtual tables and compute pushdown > Compute pushdown"
source_url: "https://www.palantir.com/docs/foundry/transforms-python/tables-compute-pushdown/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Compute pushdown

Tables backed by a [BigQuery](/docs/foundry/available-connectors/bigquery/), [Databricks](/docs/foundry/available-connectors/databricks/), or [Snowflake](/docs/foundry/available-connectors/snowflake/) connection can push Foundry authored transforms to BigQuery, Databricks, or Snowflake. This is known as "compute pushdown", and allows Foundry's pipeline management, data lineage, and security functionality to be used on top of data warehouse compute. Use [virtual table](/docs/foundry/data-integration/virtual-tables/) inputs and outputs to push down compute.

To use compute pushdown, all inputs and outputs must be virtual tables associated with the same source connection, and that source must be compute pushdown compatible (for example, BigQuery, Databricks, or Snowflake).

![Compute pushdown architecture diagram.](/docs/resources/foundry/transforms-python/compute-pushdown-diagram.png)

For more information and code examples, refer to the following source-specific compute pushdown documentation:

* [BigQuery compute pushdown](/docs/foundry/transforms-python/tables-bigquery/)
* [Databricks compute pushdown](/docs/foundry/transforms-python/tables-databricks/)
* [Snowflake compute pushdown](/docs/foundry/transforms-python/tables-snowflake/)
