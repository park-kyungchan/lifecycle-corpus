Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/data-integration

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/data-integration/application-reference.md · Documentation | Data connectivity & integration > Application reference · copied 2026-12-05 · 55 lines
  - 13 Pipeline Builder · 21 Code Repositories · 29 Data Lineage · 35 Data Connection · 39 Dataset Preview · 45 Data Health · 51 Builds
- palantir/docs/foundry/data-integration/branching.md · Documentation | Core concepts > Branching · copied 2026-12-05 · 114 lines
  - 17 Branching workflow · 32 Branching technical details · 36 Dataset branches · 51 › Dataset branch guarantees · 59 Branches in builds · 70 › Job graph compilation · 78 › Input and output resolution · 82 › Example: Building on branches · 108 › Build branch guarantees
- palantir/docs/foundry/data-integration/builds.md · Documentation | Core concepts > Builds · copied 2026-12-05 · 113 lines
  - 19 Jobs and JobSpecs · 33 › Job states · 45 Build lifecycle · 49 › Build resolution · 58 › Job execution · 67 › Staleness · 73 Cancel an individual job · 79 Branching · 86 Live logs
- palantir/docs/foundry/data-integration/change-data-capture.md · Documentation | Core concepts > Change data capture (CDC) · copied 2026-12-05 · 332 lines
  - 15 Change data capture support in Foundry · 28 Changelog metadata · 47 Change data capture in Data Connection · 62 › Enable change data capture on an external database · 90 › Set up a source connection for change data capture · 96 › Create a change data capture sync · 119 › Configure custom CDC settings per source · 141 Change data capture in streams
  - 156 Change data capture in Pipeline Builder · 160 › Process full CDC streams · 164 › Configure partial CDC streams with a backfill dataset · 193 › Apply CDC metadata to non-CDC data · 199 Change data capture in the Ontology · 210 Change data capture in Workshop · 214 Considerations when using change data capture · 218 › Backfill · 232 › Outages
  - 246 › Use changelog-shaped data from non-changelog sources · 254 › Remove changelog metadata · 261 › Enabling access to your CDC tables · 265 › Default CDC behavior · 314 › Snapshot mode considerations
- palantir/docs/foundry/data-integration/connecting-to-data.md · Documentation | Data connectivity & integration > Connecting to data · copied 2026-12-05 · 33 lines
  - 15 Data Connection · 25 HyperAuto · 29 External transforms
- palantir/docs/foundry/data-integration/data-pipeline.md · Documentation | Data connectivity & integration > What is a data pipeline? · copied 2026-12-05 · 78 lines
  - 28 Pipeline setup · 36 Build scheduling · 46 Data quality · 61 Security and governance · 71 Support processes and documentation
- palantir/docs/foundry/data-integration/dataproxy.md · Documentation | Data connectivity & integration > DataProxy · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/data-integration/datasets.md · Documentation | Core concepts > Datasets · copied 2026-12-05 · 179 lines
  - 19 Transactions · 31 › Transaction types · 35 › `SNAPSHOT` · 41 › `APPEND` · 49 › `UPDATE` · 66 › `DELETE` · 74 › Example of transaction types · 85 › Retention · 89 › View retention policies for a dataset \[Beta] · 99 Branches · 105 Dataset views · 122 Schemas · 132 › Supported field types · 161 › Schema options · 165 › File formats · 177 Backing filesystem
- palantir/docs/foundry/data-integration/flink-streaming.md · Documentation | Resource guides > Flink fundamentals · copied 2026-12-05 · 40 lines
  - 17 Flink jobs · 25 Job Managers and Task Managers · 33 Job state
- palantir/docs/foundry/data-integration/foundry-provided-drivers.md · Documentation | Data connectivity & integration > Palantir-provided drivers for JDBC sources · copied 2026-12-05 · 319 lines
  - 17 Setup · 30 Configuration options · 38 › JDBC properties · 46 Configure Foundry-provided driver syncs · 48 › SQL queries · 56 Configuration options for CData-provided drivers · 62 › Export data with CData connectors · 70 › Automatically perform test connection on source exploration · 83 › Certificate authentication · 98 › Stored procedures · 106 › OAuth 2.0 authentication
  - 134 Available drivers
- palantir/docs/foundry/data-integration/foundry-s3-api.md · Documentation | Data connectivity & integration > S3-compatible API for Foundry datasets · copied 2026-12-05 · 507 lines
  - 23 Concepts · 27 › S3 buckets correspond to Foundry datasets · 37 › Branches · 47 › Transactions · 53 › Transaction management · 65 › Authentication · 131 › Path-style URL access · 139 › Presigned URLs · 143 Setup guide · 154 › Step 1: Register a third-party application in Foundry · 166 › Step 2: Grant permissions to your third-party application's service user
  - 179 › Step 3: Generate S3 access key ID and secret access key · 262 › Step 4: Configure the S3 client · 274 Supported actions · 294 Client setup examples · 302 › AWS CLI · 340 › AWS SDK for Python (Boto3) · 365 › Spark · 398 › Cyberduck · 416 › Google Storage Transfer Service · 433 › Apache NiFi · 447 › Airbyte · 462 › DuckDB · 485 › Polars
- palantir/docs/foundry/data-integration/health-checks.md · Documentation | Core concepts > Health checks · copied 2026-12-05 · 23 lines
- palantir/docs/foundry/data-integration/iceberg-tables.md · Documentation | Core concepts > Iceberg tables · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/data-integration/media-sets.md · Documentation | Core concepts > Media sets (unstructured data) · copied 2026-12-05 · 21 lines
- palantir/docs/foundry/data-integration/overview.md · Documentation | Data connectivity & integration > Overview · copied 2026-12-05 · 37 lines
  - 15 Connecting data · 21 Data transformation · 27 Pipeline management
- palantir/docs/foundry/data-integration/reset-stream.md · Documentation | Resource guides > Reset stream · copied 2026-12-05 · 36 lines
- palantir/docs/foundry/data-integration/schedules.md · Documentation | Core concepts > Schedules · copied 2026-12-05 · 56 lines
  - 27 › Find and manage schedules · 46 › Pause a schedule · 54 › Project scope
- palantir/docs/foundry/data-integration/source-type-overview.md · Documentation | Data connectivity & integration > Overview · copied 2026-12-05 · 133 lines
  - 13 Filesystems and blob stores · 28 [JDBC sources](/docs/foundry/available-connectors/custom-jdbc-sources/) · 30 › Databases · 47 › Data warehouses · 59 › ERP and CRM · 68 [Streaming sources](/docs/foundry/data-integration/streaming-guide/) · 82 [NoSQL stores](/docs/foundry/available-connectors/nosql-stores/) · 100 [REST APIs](/docs/foundry/available-connectors/rest-apis/)
  - 102 [Other source types](/docs/foundry/available-connectors/other-source-types/) · 104 › IOT / IIOT · 114 › Geospatial systems · 123 › Productivity tools
- palantir/docs/foundry/data-integration/stream-monitoring.md · Documentation | Resource guides > Stream monitoring · copied 2026-12-05 · 155 lines
  - 23 Creating monitors · 32 Configuring ingest monitors · 59 Configuring pipeline monitors · 63 › Checkpoint metrics · 70 › Performance metrics · 76 Configuring output monitors · 87 › Time series · 104 › Geotemporal observations · 123 Viewing metrics · 131 Monitor notifications · 151 Firing alerts
- palantir/docs/foundry/data-integration/streaming-guide.md · Documentation | Resource guides > Streaming · copied 2026-12-05 · 86 lines
  - 39 1. Core concepts · 46 2. Overview · 60 3. Connect to data sources · 69 4. Transform your streaming data · 76 5. Monitor streaming pipelines \[Beta] · 82 6. Development tools
- palantir/docs/foundry/data-integration/streaming-profiles.md · Documentation | Resource guides > Streaming profiles · copied 2026-12-05 · 67 lines
  - 19 When to use streaming profiles · 29 Set up a streaming profile · 47 Project references · 55 Import profiles as Project references · 63 Use large streaming profiles
- palantir/docs/foundry/data-integration/streams.md · Documentation | Core concepts > Streams · copied 2026-12-05 · 123 lines
  - 15 Stream storage · 17 › Hot buffer · 21 › Cold buffer · 25 Stream processing · 27 › Read data from a stream · 31 › Transactions · 35 › Stream types · 45 › Partitions · 51 › Supported field types · 71 › Streaming Jobs · 75 › Checkpointing · 84 Streaming consistency guarantees · 88 › AT\_LEAST\_ONCE semantics · 101 › `EXACTLY_ONCE` semantics · 115 › Latency trade-offs
- palantir/docs/foundry/data-integration/views.md · Documentation | Core concepts > Views · copied 2026-12-05 · 113 lines
  - 31 Create a View · 39 › Select backing datasets · 47 › Add a primary key · 61 › Resolve duplicate keys · 65 › Select a deletion column · 69 › Deduplication and deletion in practice · 93 › Use Views · 99 › Remove Markings with Views
- palantir/docs/foundry/data-integration/virtual-tables.md · Documentation | Core concepts > Virtual tables · copied 2026-12-05 · 239 lines
  - 24 Supported sources · 38 › Iceberg catalogs · 50 Supported Foundry workflows · 83 Virtual table compatibility matrix by source & table type · 102 Set up a connection for a virtual table · 108 › Create virtual tables · 142 › Virtual tables in Code Repositories · 157 Viewing virtual table details · 168 Update detection for virtual table inputs · 180 › Enable update detection
  - 194 Configure objects backed by virtual tables · 200 Using virtual tables vs syncing to datasets · 206 › Benefits of using virtual tables · 216 › Drawbacks of using virtual tables · 224 › Limitations of using virtual tables · 237 Compute for queries on virtual tables
