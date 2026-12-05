---
title: "Documentation | SQL > Overview"
source_url: "https://www.palantir.com/docs/foundry/transforms-sql/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SQL transforms

To write and run SQL interactively in Foundry, use [SQL Studio](/docs/foundry/sql-warehousing/sql-studio/). SQL Studio provides a dedicated workspace for exploring data, iterating on queries, and reading or writing tabular data with features such as autocomplete, inline error reporting, and result visualization.

SQL transforms provide an alternative for authoring data transformations with Spark SQL in Code Repositories. Use SQL transforms when you want to maintain SQL as part of a code repository rather than develop queries in an interactive editor. SQL transforms support filtering, aggregations, derivations, window functions, and other Spark SQL capabilities.

Get started with SQL transforms using the [simple batch pipeline tutorial](/docs/foundry/building-pipelines/create-batch-pipeline-cr/), or explore the [Spark SQL reference](/docs/foundry/transforms-sql/spark-reference/). Foundry does not support incremental transforms in SQL.
