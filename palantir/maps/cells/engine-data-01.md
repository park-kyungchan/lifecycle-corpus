Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: data (`engine-data`) (part 1 of 2)

How the Engine holds and serves the objects: storage and indexing, query at scale, and subscriptions to changes in real time.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Part 1 of 2, listed in palantir/maps/cells/engine-data.md; next palantir/maps/cells/engine-data-02.md.

## `engine-data.aggregation`: What can an aggregation compute and group by, and how many results does it return?

- decides: palantir/docs/foundry/functions/api-object-sets.md:249-252 · docs copy, copied 2026-11-28 · § Computing aggregations
- decides: palantir/docs/foundry/functions/api-object-sets.md:274-275 · docs copy, copied 2026-11-28 · § Grouping objects by properties
- decides: palantir/docs/foundry/functions/create-custom-aggregation.md:24-24 · docs copy, copied 2026-11-28 · § Loading an aggregation
- decides: palantir/docs/foundry/functions/optimize-performance.md:430-432 · docs copy, copied 2026-12-05 · § Prefer using the Objects API where possible
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:221-221 · docs copy, copied 2026-11-28 · § Group-by strategy mapping
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:252-262 · docs copy, copied 2026-11-28 · § Grouping
- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:62-62 · docs copy, copied 2026-11-28 · § Functions
- decides: palantir/docs/foundry/ontology-sdk/java-osdk.md:783-790 · docs copy, copied 2026-11-28 · § Range grouping
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1201-1201 · docs copy, copied 2026-11-20 · § `Or` filter
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1207-1216 · docs copy, copied 2026-11-20 · § `Or` filter
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1260-1266 · docs copy, copied 2026-11-20 · § Types of aggregations
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1569-1571 · docs copy, copied 2026-11-20 · § Range grouping
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1648-1648 · docs copy, copied 2026-11-20 · § Datetime grouping
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:1052-1060 · docs copy, copied 2026-11-28 · § Group by linked object properties
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1393-1393 · docs copy, copied 2026-11-20 · § Numeric aggregations

## `engine-data.aggregation-accuracy`: Is an aggregation over many buckets exact, and how does a caller ask for an accurate result?

- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:11-11 · docs copy, copied 2026-11-28 · § Aggregation considerations
- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:15-16 · docs copy, copied 2026-11-28 · § Aggregation considerations
- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:34-34 · docs copy, copied 2026-11-28 · § Object Explorer and Workshop
- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:56-56 · docs copy, copied 2026-11-28 · § Ontology SDK (OSDK)
- decides: palantir/docs/foundry/object-backend/aggregation-considerations.md:62-62 · docs copy, copied 2026-11-28 · § Functions
- also: palantir/docs/foundry/object-backend/aggregation-considerations.md:52-52 · docs copy, copied 2026-11-28 · § Quiver pivot table and Workshop pivot table
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:869-871 · docs copy, copied 2026-11-28 · § Approximate distinct

## `engine-data.data-plane`: Which guarantees hold for the data beneath the Ontology when it is stored or computed on an external platform?

- decides: palantir/docs/foundry/architecture-center/multimodal-data-plane.md:25-25 · docs copy, copied 2026-12-05 · § Any data: MMDP's open data architecture
- decides: palantir/docs/foundry/architecture-center/multimodal-data-plane.md:25-27 · docs copy, copied 2026-12-05 · § Any data: MMDP's open data architecture
- also: palantir/docs/foundry/architecture-center/multimodal-data-plane.md:35-35 · docs copy, copied 2026-12-05 · § MMDP: Openness beyond tabular data
- said (latest): palantir/talks/devcon7/devcon7-07-8DQPp2hp0xc.md:51-53 · talk transcript, devcon7 · § [01:26-03:26] Data layer requirements and how Foundry meets them · confirmed by palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:62-62 · talk transcript, devcon5 · § [01:07-03:55] The three pillars of the data platform · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:64-66 · talk transcript, devcon5 · § [01:07-03:55] The three pillars of the data platform · confirmed by palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:68-68 · talk transcript, devcon5 · § [01:07-03:55] The three pillars of the data platform · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:114-116 · talk transcript, devcon5 · § [14:10-15:21] Federated virtual table transforms · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:120-126 · talk transcript, devcon5 · § [15:21-16:15] Snowflake integration · confirmed by palantir/docs/foundry/architecture-center/multimodal-data-plane.md

## `engine-data.data-restrictions`: Which values does the object store refuse when it indexes an object type, and what happens to a batch or a stream that holds one?

- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:9-11 · docs copy, copied 2026-12-05 · § Data restrictions
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:11-11 · docs copy, copied 2026-12-05 · § Data restrictions
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:29-29 · docs copy, copied 2026-12-05 · § Property type restrictions
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:32-36 · docs copy, copied 2026-12-05 · § Property type restrictions
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:42-49 · docs copy, copied 2026-12-05 · § Property size limits
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:53-53 · docs copy, copied 2026-12-05 · § Recommendations for large data
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:54-54 · docs copy, copied 2026-12-05 · § Recommendations for large data
- decides: palantir/docs/foundry/object-indexing/direct-datasources.md:76-76 · docs copy, copied 2026-11-28 · § Logging
- decides: palantir/docs/foundry/object-indexing/faq.md:90-90 · docs copy, copied 2026-11-28 · § What are some common mistakes that may lead to unintended consequences?
- also: palantir/docs/foundry/object-indexing/faq.md:21-23 · docs copy, copied 2026-11-28 · § Why might an indexing job fail even though it was successfully registered with Object Storage v1 (Phonograph) before?

## `engine-data.fast-filter`: Which filters and sorts stay on the indexed path, and how is a model that hits the query limits restructured?

- decides: palantir/docs/foundry/functions/api-object-sets.md:15-15 · docs copy, copied 2026-11-28 · § API: Object sets
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:105-107 · docs copy · § Best practices for working within OSS limitations
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:109-115 · docs copy · § Best practices for working within OSS limitations
- decides: palantir/docs/foundry/ontology/derived-properties.md:91-95 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/functions/typescript-v2-migration.md:146-150 · docs copy, copied 2026-11-28 · § Query the Ontology

## `engine-data.indexing-cost`: What drives the compute and the storage that indexing an object type costs, and how are they kept low?

- decides: palantir/docs/foundry/ontologies/compute-usage.md:15-15 · docs copy, copied 2026-11-28 · § Measuring compute usage from Ontology indexing
- decides: palantir/docs/foundry/ontologies/compute-usage.md:30-39 · docs copy, copied 2026-11-28 · § Drivers of usage for Ontology indexing
- decides: palantir/docs/foundry/ontologies/compute-usage.md:41-41 · docs copy, copied 2026-11-28 · § Drivers of usage for Ontology indexing
- decides: palantir/docs/foundry/ontologies/compute-usage.md:45-49 · docs copy, copied 2026-11-28 · § Managing Ontology indexing compute
- decides: palantir/docs/foundry/ontologies/compute-usage.md:51-51 · docs copy, copied 2026-11-28 · § Managing Ontology indexing compute
- decides: palantir/docs/foundry/ontologies/volume-usage.md:17-17 · docs copy, copied 2026-11-28 · § Measuring Ontology volume
- decides: palantir/docs/foundry/ontologies/volume-usage.md:35-35 · docs copy, copied 2026-11-28 · § Factors that drive Ontology volume
- decides: palantir/docs/foundry/ontologies/volume-usage.md:40-40 · docs copy, copied 2026-11-28 · § Managing Ontology volume
- decides: palantir/docs/foundry/ontologies/volume-usage.md:42-42 · docs copy, copied 2026-11-28 · § Managing Ontology volume
- also: palantir/docs/foundry/ontologies/volume-usage.md:11-11 · docs copy, copied 2026-11-28 · § Ontology volume usage

## `engine-data.indexing-failure`: What happens when an indexing job fails: is it retried, and what limits the size of an index?

- decides: palantir/docs/foundry/object-indexing/faq.md:27-27 · docs copy, copied 2026-11-28 · § One of the jobs failed but might succeed if I retry. How do I trigger a rebuild?
- decides: palantir/docs/foundry/object-indexing/faq.md:31-33 · docs copy, copied 2026-11-28 · § Is there a limit to the size of data that can be indexed?

## `engine-data.indexing-mode`: When is an object type's data indexed incrementally rather than in full, and how fresh are its objects after a datasource changes?

- decides: palantir/docs/foundry/object-backend/object-storage-v2-breaking-changes.md:41-42 · docs copy, copied 2026-11-28 · § Changelog and incremental updates
- decides: palantir/docs/foundry/object-databases/object-storage-v1.md:46-46 · docs copy, copied 2026-11-28 · § Incremental and batch reindexing
- also: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:11-11 · docs copy, copied 2026-11-28 · § Funnel streaming pipelines
- also: palantir/docs/foundry/ontologies/compute-usage.md:51-51 · docs copy, copied 2026-11-28 · § Managing Ontology indexing compute

## `engine-data.load-all`: When may a function load every object of a set into memory, and what should it use instead?

- decides: palantir/docs/foundry/functions/api-object-sets.md:17-17 · docs copy, copied 2026-11-28 · § API: Object sets
- decides: palantir/docs/foundry/functions/api-object-sets.md:192-197 · docs copy, copied 2026-11-28 · § Retrieving all objects
- decides: palantir/docs/foundry/functions/manage-functions.md:110-113 · docs copy, copied 2026-11-28 · § Object set limits with TypeScript v1
- decides: palantir/docs/foundry/functions/optimize-performance.md:145-151 · docs copy, copied 2026-12-05 · § Load objects efficiently
- decides: palantir/docs/foundry/functions/optimize-performance.md:313-315 · docs copy, copied 2026-12-05 · § Best practice: Backend aggregations
- decides: palantir/docs/foundry/functions/optimize-performance.md:617-623 · docs copy, copied 2026-12-05 · § Write efficient ontology edits
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:437-460 · docs copy, copied 2026-11-28 · § Load objects into memory
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:142-146 · docs copy, copied 2026-11-28 · § Load pages of example restaurants
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:194-205 · docs copy, copied 2026-11-28 · § Load all example restaurants

## `engine-data.paging`: How should a client page through a large object set, and is a read over several pages consistent?

- decides: palantir/docs/foundry/functions/api-object-sets.md:201-201 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/functions/api-object-sets.md:203-210 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/functions/api-object-sets.md:222-222 · docs copy, copied 2026-11-28 · § Ordering and limiting
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:266-266 · docs copy, copied 2026-11-28 · § Ordering and loading
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:86-88 · docs copy · § Pagination and memory limits
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:445-452 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:456-456 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:458-463 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:482-482 · docs copy, copied 2026-11-28 · § Paging consistency and snapshots
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:84-88 · docs copy, copied 2026-11-20 · § TypeScript OSDK
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:164-173 · docs copy, copied 2026-11-20 · § TypeScript OSDK
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:537-544 · docs copy, copied 2026-11-20 · § Apply property modifiers
- also: palantir/docs/foundry/object-backend/overview.md:52-62 · docs copy · § Object sets
- also: palantir/docs/foundry/ontology-sdk/java-osdk.md:118-130 · docs copy, copied 2026-11-28 · § Fetch options
  - conflict `toolchain-data.osdk-interface-language-support`: Which Ontology SDK languages support interfaces.
    - TypeScript only; Java and Python support in development · palantir/docs/foundry/interfaces/interface-overview.md:54-58 · undated · docs copy
    - Python OSDK (v2.0.0) interface code examples available: load, page, order, filter interfaces, convert to object types · palantir/docs/foundry/release-notes/2025.md:23-27 · 2025-12-22 · docs copy, copied 2026-12-05
    - Java OSDK reads interface object sets (Interface fetchStream with includeAllBaseObjectProperties) · palantir/docs/foundry/ontology-sdk/java-osdk.md:122-126 · undated · docs copy, copied 2026-11-28
    - current: TypeScript, Python and Java OSDKs support interfaces. Why: The dated 2025-12-22 release note documents working Python interface operations and the Java OSDK page documents an interface method, so the interface overview sentence is stale.
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:150-156 · docs copy, copied 2026-11-28 · § Load pages of example restaurants
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:490-490 · docs copy, copied 2026-11-28 · § Snapshots in functions and actions
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:546-551 · docs copy, copied 2026-11-20 · § Apply property modifiers

## `engine-data.primary-key-duplicates`: How are duplicate primary keys and deleted rows treated when objects are indexed incrementally?

- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:15-15 · docs copy, copied 2026-12-05 · § Primary keys and uniqueness
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:17-17 · docs copy, copied 2026-12-05 · § Primary keys and uniqueness
- decides: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:83-93 · docs copy · § Incremental indexing of incremental datasets
- decides: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:106-115 · docs copy · § Iceberg table datasources
- decides: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:119-123 · docs copy · § Views incremental indexing
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:77-79 · docs copy · § Incremental indexing (default)
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:127-131 · docs copy · § Full reindexing (special cases)

## `engine-data.query-cost`: What does a query, an aggregation, a search around or an action on the Ontology cost, and to which resource is the cost attributed?

- decides: palantir/docs/foundry/ontologies/query-compute-usage.md:40-42 · docs copy, copied 2026-11-28 · § Investigating Foundry compute usage from Ontology queries
- decides: palantir/docs/foundry/ontologies/query-compute-usage.md:42-42 · docs copy, copied 2026-11-28 · § Investigating Foundry compute usage from Ontology queries
- decides: palantir/docs/foundry/ontologies/query-compute-usage.md:85-85 · docs copy, copied 2026-11-28 · § Factor 2: Query type
- decides: palantir/docs/foundry/ontologies/query-compute-usage.md:88-99 · docs copy, copied 2026-11-28 · § Factor 2: Query type
- decides: palantir/docs/foundry/ontologies/query-compute-usage.md:101-103 · docs copy, copied 2026-11-28 · § Factor 2: Query type
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:73-73 · docs copy, copied 2026-11-28 · § Factor 1: Number of users and agents
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:151-151 · docs copy, copied 2026-11-28 · § Understanding drivers of Foundry compute usage with Ontology queries \[Legacy]
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:153-153 · docs copy, copied 2026-11-28 · § Understanding drivers of Foundry compute usage with Ontology queries \[Legacy]

## `engine-data.query-thresholds`: How many objects can one query load or search around before it slows, times out or fails?

- decides: palantir/docs/foundry/functions/api-object-sets.md:128-130 · docs copy, copied 2026-11-28 · § Search Around
  - conflict `engine-data.search-around-result-limit`: The maximum size of the result object set of a single Search Around on Object Storage v2.
    - 100,000 objects by default; higher scale only after contacting Palantir Support · palantir/docs/foundry/object-backend/overview.md:112-113 · undated · docs copy
    - 10 million objects per Search Around (leaf set), 30 million total; above 100,000 OSS switches to Spark automatically · palantir/docs/foundry/ontologies/oss-limitations.md:76-78 · undated · docs copy
    - 10 million objects on OSv2 (100,000 on OSv1) · palantir/docs/foundry/functions/api-object-sets.md:129-129 · undated · docs copy, copied 2026-11-28
    - fewer than 10 million objects on OSv2 (input under 100,000 on OSv1) · palantir/docs/foundry/quiver/quiver-best-practices.md:57-57 · undated · docs copy, copied 2026-12-05
    - current: 10 million objects (OSv2); 100,000 is the in-memory-to-Spark threshold and the OSv1 limit. Why: Three pages, including the dedicated OSS limits page, give 10 million and explain 100,000 as the automatic Spark switch threshold, so the overview bullet reads as the older pre-Spark default.
- decides: palantir/docs/foundry/functions/api-object-sets.md:145-145 · docs copy, copied 2026-11-28 · § Search Around
- decides: palantir/docs/foundry/functions/api-object-sets.md:188-188 · docs copy, copied 2026-11-28 · § Retrieving all objects
- decides: palantir/docs/foundry/functions/manage-functions.md:108-115 · docs copy, copied 2026-11-28 · § Object set limits with TypeScript v1
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:41-46 · docs copy · § OSS execution flow for Object Storage v2
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:65-70 · docs copy · § Object Storage v1 (Phonograph) \[Planned deprecation]
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:76-79 · docs copy · § Object Storage v2
  - conflict `engine-data.search-around-result-limit`: as above
- decides: palantir/docs/foundry/ontologies/oss-limitations.md:81-82 · docs copy · § Object Storage v2
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:148-148 · docs copy, copied 2026-11-28 · § Load pages of example restaurants
- also: palantir/docs/foundry/functions/api-objects-links.md:60-60 · docs copy, copied 2026-11-28 · § Link types
- also: palantir/docs/foundry/object-backend/overview.md:48-48 · docs copy · § Object Set Service (OSS)
- also: palantir/docs/foundry/ontologies/oss-limitations.md:20-33 · docs copy · § Query execution strategies
- also: palantir/docs/foundry/ontologies/oss-limitations.md:92-99 · docs copy · § Understanding Search Around result sets
- also: palantir/docs/foundry/ontologies/oss-limitations.md:117-118 · docs copy · § Best practices for working within OSS limitations
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:135-135 · docs copy, copied 2026-11-28 · § Measuring compute with Object Storage v2 \[Legacy]
- also: palantir/docs/foundry/ontology-sdk/java-osdk.md:51-55 · docs copy, copied 2026-11-28 · § Load a stream of `Restaurants`

## `engine-data.sort-order`: How are string values ordered when a query sorts by a property?

- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:398-398 · docs copy, copied 2026-11-28 · § Load ordered results
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:460-460 · docs copy, copied 2026-11-20 · § Apply property modifiers
- also: palantir/docs/foundry/ontology-sdk/java-osdk.md:152-152 · docs copy, copied 2026-11-28 · § Load ordered results

## `engine-data.sql`: Can the Ontology be queried with SQL, and does SQL keep its security, interfaces, branches and scenarios?

- decides: palantir/docs/foundry/sql-warehousing/ontology-sql.md:11-11 · docs copy, copied 2026-12-05 · § Ontology SQL
- decides: palantir/docs/foundry/sql-warehousing/ontology-sql.md:218-218 · docs copy, copied 2026-12-05 · § Query structure limitations
- decides: palantir/docs/foundry/sql-warehousing/ontology-sql.md:252-254 · docs copy, copied 2026-12-05 · § Supported ontology features
- also: palantir/docs/foundry/announcements/2026-11.md:429-434 · docs copy, copied 2026-12-05 · § Ontology SQL and SQL functions are GA
  - conflict `engine-data.ontology-sql-api-endpoint-stage`: Whether Ontology SQL can be relied on as a stable (non-preview) capability through the public REST API endpoint executeOntologySqlQuery.
    - POST /api/v2/sqlQueries/executeOntology is in preview, may be modified or removed, needs preview=true · palantir/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-ontology-sql-query.md:11-17 · undated · docs copy, copied 2026-12-05
    - Ontology SQL is generally available on all enrollments · palantir/docs/foundry/announcements/2026-11.md:425-429 · 2026-11-12 · docs copy, copied 2026-12-05
    - current: preview for the REST endpoint; GA for Ontology SQL inside Foundry applications. Why: The endpoint page copied 2026-12-05, after the GA date, still requires preview=true, and the GA announcement names applications, functions and the OSDK but not the REST API, so the two statements differ by scope more than by date.
  - conflict `engine-data.ontology-sql-release-stage`: The release stage of Ontology SQL in Foundry applications.
    - generally available on all enrollments as of the week of 9 November 2026 · palantir/docs/foundry/announcements/2026-11.md:425-429 · 2026-11-12 · docs copy, copied 2026-12-05
    - generally available (GA) · palantir/docs/foundry/release-notes/2026.md:1326-1332 · 2026-11-12 · docs copy, copied 2026-12-05
    - beta; contact Palantir Support to enable · palantir/docs/foundry/object-explorer/analyze-sql.md:9-12 · undated · docs copy, copied 2026-12-05
    - beta · palantir/docs/foundry/quiver/card-ontology-sql.md:9-12 · undated · docs copy, copied 2026-12-05
    - current: generally available (since the week of 2026-11-09). Why: The dated GA announcement is the latest explicit status change; the undated beta callouts on the Object Explorer and Quiver pages were not updated.
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:292-292 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- said (latest): palantir/talks/devcon6/devcon6-13-R-JBTgydLy0.md:39-39 · talk transcript, devcon6 · § [00:00-00:50] SQL Studio · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:74-74 · talk transcript, devcon5 · § [03:55-05:23] Deep dive: the SQL console and why SQL · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:80-80 · talk transcript, devcon5 · § [05:23-06:39] Fast by design, Furnace, and agents · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon5/devcon5-08-0tdfM8SIbz8.md:100-100 · talk transcript, devcon5 · § [10:07-11:16] SQL roadmap · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:38-38 · talk transcript, devcon6 · § [00:00-00:23] SQL in Workshop · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:39-39 · talk transcript, devcon6 · § [00:03-00:25] Announcing Ontology SQL · confirmed by palantir/docs/foundry/announcements/2026-11.md
- said: palantir/talks/devcon6/devcon6-17-hFbogwIcuEk.md:43-43 · talk transcript, devcon6 · § [00:25-00:42] Supported primitives and access · confirmed by palantir/docs/foundry/sql-warehousing/ontology-sql.md

## `engine-data.storage-limits`: Which store holds and indexes the objects, and what limits does it set on objects edited per action and properties per type?

- decides: palantir/docs/foundry/action-types/scale-property-limits.md:25-29 · docs copy, copied 2026-11-28 · § Edit limits
- decides: palantir/docs/foundry/object-backend/overview.md:102-113 · docs copy · § Object Storage v2 architecture
  - conflict `engine-data.search-around-result-limit`: The maximum size of the result object set of a single Search Around on Object Storage v2.
    - 100,000 objects by default; higher scale only after contacting Palantir Support · palantir/docs/foundry/object-backend/overview.md:112-113 · undated · docs copy
    - 10 million objects per Search Around (leaf set), 30 million total; above 100,000 OSS switches to Spark automatically · palantir/docs/foundry/ontologies/oss-limitations.md:76-78 · undated · docs copy
    - 10 million objects on OSv2 (100,000 on OSv1) · palantir/docs/foundry/functions/api-object-sets.md:129-129 · undated · docs copy, copied 2026-11-28
    - fewer than 10 million objects on OSv2 (input under 100,000 on OSv1) · palantir/docs/foundry/quiver/quiver-best-practices.md:57-57 · undated · docs copy, copied 2026-12-05
    - current: 10 million objects (OSv2); 100,000 is the in-memory-to-Spark threshold and the OSv1 limit. Why: Three pages, including the dedicated OSS limits page, give 10 million and explain 100,000 as the automatic Spark switch threshold, so the overview bullet reads as the older pre-Spark default.
- also: palantir/docs/foundry/object-backend/overview.md:19-23 · docs copy · § Functional components and architecture
- also: palantir/docs/foundry/object-backend/overview.md:36-36 · docs copy · § Ontology Metadata Service (OMS)
- also: palantir/docs/foundry/object-backend/overview.md:42-44 · docs copy · § Object databases
- also: palantir/docs/foundry/object-backend/overview.md:70-70 · docs copy · § Object Data Funnel
- also: palantir/docs/foundry/object-backend/overview.md:98-98 · docs copy · § Object Storage v2 architecture
- also: palantir/docs/foundry/object-databases/object-storage-v1.md:26-26 · docs copy, copied 2026-11-28 · § Registration
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:18-24 · docs copy · § Components of a Funnel batch pipeline
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:31-43 · docs copy · § Changelog
- also: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:59-61 · docs copy · § Live pipelines
- also: palantir/docs/foundry/object-indexing/overview.md:11-11 · docs copy, copied 2026-11-28 · § Indexing

## `engine-data.streaming`: When should an object type be backed by a stream or a direct datasource, and what does it give up in edits, ordering and size?

- decides: palantir/docs/foundry/object-indexing/direct-datasources.md:15-17 · docs copy, copied 2026-11-28 · § Direct datasources \[Beta]
- decides: palantir/docs/foundry/object-indexing/direct-datasources.md:27-27 · docs copy, copied 2026-11-28 · § Source timestamp property
- decides: palantir/docs/foundry/object-indexing/direct-datasources.md:29-33 · docs copy, copied 2026-11-28 · § Source timestamp property
- decides: palantir/docs/foundry/object-indexing/direct-datasources.md:97-97 · docs copy, copied 2026-11-28 · § I replayed my streaming pipeline and now all of my objects are missing. Why is this happening?
- decides: palantir/docs/foundry/object-indexing/faq.md:41-41 · docs copy, copied 2026-11-28 · § What is the expected latency for streaming into the Ontology?
- decides: palantir/docs/foundry/object-indexing/faq.md:47-47 · docs copy, copied 2026-11-28 · § What is the expected throughput for streaming into Ontology?
- decides: palantir/docs/foundry/object-indexing/faq.md:51-51 · docs copy, copied 2026-11-28 · § Can I specify a timestamp that my objects will be deduplicated by when using stream datasources in the Ontology?
- decides: palantir/docs/foundry/object-indexing/faq.md:59-59 · docs copy, copied 2026-11-28 · § Can I write partial rows to the Ontology when using stream datasources? Can I update a few properties at a time instead of providing the entire object?
- decides: palantir/docs/foundry/object-indexing/faq.md:67-67 · docs copy, copied 2026-11-28 · § Is streaming supported for [object databases](../object-databases/) other than [Object Storage v2](/docs/foundry/object-backend/overview/#object-storage-v2-architecture) ([materializations](/docs/foundry/object-edits/materializations/) or [Automate](/docs/foundry/automate/overview/), for example)?
- decides: palantir/docs/foundry/object-indexing/faq.md:75-75 · docs copy, copied 2026-11-28 · § My [Funnel streaming pipeline](funnel-streaming-pipelines.md) is always running. How can I cancel it?
- decides: palantir/docs/foundry/object-indexing/faq.md:98-98 · docs copy, copied 2026-11-28 · § How do retention windows work?
- decides: palantir/docs/foundry/object-indexing/faq.md:106-106 · docs copy, copied 2026-11-28 · § Why is my stream source being indexed in batch or failing with duplicate errors?
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:20-20 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:25-25 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:27-27 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:28-28 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:51-51 · docs copy, copied 2026-11-28 · § Configuring streaming object types
- decides: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:61-63 · docs copy, copied 2026-11-28 · § Debugging streaming pipelines
- also: palantir/docs/foundry/object-indexing/direct-datasources.md:15-15 · docs copy, copied 2026-11-28 · § Direct datasources \[Beta]
- also: palantir/docs/foundry/object-indexing/direct-datasources.md:35-35 · docs copy, copied 2026-11-28 · § Source timestamp property
- also: palantir/docs/foundry/object-indexing/faq.md:79-85 · docs copy, copied 2026-11-28 · § How can I cut over my stream datasource from one stream to another without downtime?
- also: palantir/docs/foundry/object-indexing/faq.md:110-110 · docs copy, copied 2026-11-28 · § Can I query object types with streaming datasources through [Ontology functions](/docs/foundry/functions/functions-on-objects/)?
- also: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:55-57 · docs copy, copied 2026-11-28 · § Configuring streaming object types
- also: palantir/docs/foundry/object-indexing/overview.md:15-15 · docs copy, copied 2026-11-28 · § Indexing

## `engine-data.subscription`: Which object sets can an application subscribe to, and what must it do when the stream falls out of date?

- decides: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:39-39 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets with the TypeScript OSDK
- decides: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:153-161 · docs copy, copied 2026-11-20 · § `onSuccessfulSubscription`
- decides: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:313-315 · docs copy, copied 2026-11-20 · § `refreshObjectSet`
- decides: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:385-389 · docs copy, copied 2026-11-20 · § `subscriptionClosed`
- also: palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md:26-26 · docs copy, copied 2026-11-28 · § Current product limitations of streaming object types
- also: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:17-17 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets with the TypeScript OSDK
- also: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:33-33 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets with the TypeScript OSDK
- also: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:96-103 · docs copy, copied 2026-11-20 · § `onChange`
- also: palantir/docs/foundry/ontology-sdk/typescript-subscriptions.md:140-149 · docs copy, copied 2026-11-20 · § Property nullability
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:15-29 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets via WebSocket
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:72-80 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets via WebSocket
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:132-132 · docs copy, copied 2026-11-20 · § Subscribe to changes in object sets via WebSocket
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:183-220 · docs copy, copied 2026-11-20 · § `subscribeResponses`
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:263-270 · docs copy, copied 2026-11-20 · § `objectSetChanged`
- also: palantir/docs/foundry/ontology-sdk/websocket-subscriptions.md:394-398 · docs copy, copied 2026-11-20 · § `subscriptionClosed`

## `engine-data.vector-search`: How many neighbours can a nearest-neighbour query over a vector property return?

- decides: palantir/docs/foundry/functions/api-object-sets.md:149-151 · docs copy, copied 2026-11-28 · § K-nearest neighbors (KNN)
- decides: palantir/docs/foundry/functions/api-object-sets.md:157-157 · docs copy, copied 2026-11-28 · § K-nearest neighbors (KNN)
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:304-306 · docs copy, copied 2026-11-28 · § Ordering and loading
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:1173-1179 · docs copy, copied 2026-11-20 · § `Or` filter
- decides: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:45-47 · docs copy, copied 2026-12-05 · § Create a simple semantic search workflow within Workshop using a KNN object set (no-code)
- decides: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:59-59 · docs copy, copied 2026-12-05 · § Create a simple semantic search workflow within Workshop using a KNN object set (no-code)
- decides: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:96-96 · docs copy, copied 2026-12-05 · § Example semantic search function
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:159-161 · docs copy, copied 2026-11-28 · § Nearest neighbor object set filtering
- also: palantir/docs/foundry/ontology/overview-semantic-search.md:17-17 · docs copy, copied 2026-11-28 · § Semantic search
- also: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:262-262 · docs copy, copied 2026-12-05 · § functions-typescript/src/semanticSearch.ts
- also: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:289-295 · docs copy, copied 2026-12-05 · § functions-typescript/src/semanticSearch.ts
- also: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:91-91 · docs copy, copied 2026-12-05 · § Example semantic search function
- also: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:98-98 · docs copy, copied 2026-12-05 · § Example semantic search function

## Conflict `engine-data.ontology-sql-api-endpoint-stage`: Whether Ontology SQL can be relied on as a stable (non-preview) capability through the public REST API endpoint executeOntologySqlQuery.

- POST /api/v2/sqlQueries/executeOntology is in preview, may be modified or removed, needs preview=true · palantir/docs/foundry/api/v2/sql-queries-v2-resources/sql-queries/execute-ontology-sql-query.md:11-17 · undated · docs copy, copied 2026-12-05
- Ontology SQL is generally available on all enrollments · palantir/docs/foundry/announcements/2026-11.md:425-429 · 2026-11-12 · docs copy, copied 2026-12-05
- current: preview for the REST endpoint; GA for Ontology SQL inside Foundry applications. Why: The endpoint page copied 2026-12-05, after the GA date, still requires preview=true, and the GA announcement names applications, functions and the OSDK but not the REST API, so the two statements differ by scope more than by date.

## Conflict `engine-data.ontology-sql-release-stage`: The release stage of Ontology SQL in Foundry applications.

- generally available on all enrollments as of the week of 9 November 2026 · palantir/docs/foundry/announcements/2026-11.md:425-429 · 2026-11-12 · docs copy, copied 2026-12-05
- generally available (GA) · palantir/docs/foundry/release-notes/2026.md:1326-1332 · 2026-11-12 · docs copy, copied 2026-12-05
- beta; contact Palantir Support to enable · palantir/docs/foundry/object-explorer/analyze-sql.md:9-12 · undated · docs copy, copied 2026-12-05
- beta · palantir/docs/foundry/quiver/card-ontology-sql.md:9-12 · undated · docs copy, copied 2026-12-05
- current: generally available (since the week of 2026-11-09). Why: The dated GA announcement is the latest explicit status change; the undated beta callouts on the Object Explorer and Quiver pages were not updated.
