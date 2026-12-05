Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/object-indexing

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/object-indexing/data-restrictions.md · Documentation | Indexing > Data restrictions · copied 2026-12-05 · 54 lines
  - 13 Primary keys and uniqueness · 27 Property type restrictions · 40 Property size limits · 51 › Recommendations for large data
- palantir/docs/foundry/object-indexing/direct-datasources.md · Documentation | Indexing > Direct datasources · copied 2026-11-28 · 105 lines
  - 19 Configure a direct datasource · 25 Source timestamp property · 45 Debugging · 47 › Navigate between a direct datasource writer and its object type · 55 › Liveness · 65 › Stream metrics · 74 › Logging · 89 FAQ · 91 › After I deploy the pipeline, the streaming job consistently fails before it can start. Is this expected?
  - 95 › I replayed my streaming pipeline and now all of my objects are missing. Why is this happening? · 99 › I am missing objects that I expect to exist in the Ontology. How can I debug this?
- palantir/docs/foundry/object-indexing/faq.md · Documentation | Indexing > FAQ · copied 2026-11-28 · 110 lines
  - 11 How do I know when an object type has been indexed into OSv2? · 17 Why might an indexing job fail even though it was successfully registered with Object Storage v1 (Phonograph) before? · 25 One of the jobs failed but might succeed if I retry. How do I trigger a rebuild? · 29 Is there a limit to the size of data that can be indexed?
  - 35 Can I backfill large scale historical data for [object types with streaming datasources](/docs/foundry/object-indexing/funnel-streaming-pipelines/)? · 39 What is the expected latency for streaming into the Ontology? · 45 What is the expected throughput for streaming into Ontology?
  - 49 Can I specify a timestamp that my objects will be deduplicated by when using stream datasources in the Ontology? · 53 Does Ontology streaming support change data capture (CDC) workflows? · 57 Can I write partial rows to the Ontology when using stream datasources? Can I update a few properties at a time instead of providing the entire object?
  - 61 Can I use Ontology streaming for [many-to-many link types](/docs/foundry/object-link-types/create-link-type/)?
  - 65 Is streaming supported for [object databases](../object-databases/) other than [Object Storage v2](/docs/foundry/object-backend/overview/#object-storage-v2-architecture) ([materializations](/docs/foundry/object-edits/materializations/) or [Automate](/docs/foundry/automate/overview/), for example)?
  - 69 Are [materializations](/docs/foundry/object-edits/materializations/) supported for object types with stream datasources? · 73 My [Funnel streaming pipeline](funnel-streaming-pipelines.md) is always running. How can I cancel it? · 77 How can I cut over my stream datasource from one stream to another without downtime?
  - 87 What are some common mistakes that may lead to unintended consequences? · 92 What is the cost of Ontology streaming? · 96 How do retention windows work? · 104 Why is my stream source being indexed in batch or failing with duplicate errors? · 108 Can I query object types with streaming datasources through [Ontology functions](/docs/foundry/functions/functions-on-objects/)?
- palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md · Funnel batch pipelines · copy date not recorded · 169 lines
  - 16 Components of a Funnel batch pipeline · 29 › Changelog · 33 › Merge changes · 37 › Indexing · 41 › Hydration · 51 Live and replacement Funnel pipelines · 57 › Live pipelines · 63 › Replacement pipelines · 71 Incremental and full reindexing · 75 › Incremental indexing (default) · 125 › Full reindexing (special cases) · 135 Monitor Funnel pipelines · 147 Debug a pipeline
  - 157 Table of Contents · 166 Page Navigation
- palantir/docs/foundry/object-indexing/funnel-streaming-pipelines.md · Documentation | Indexing > Funnel streaming pipelines · copied 2026-11-28 · 69 lines
  - 18 Current product limitations of streaming object types · 30 Configuring streaming object types · 59 Debugging streaming pipelines
- palantir/docs/foundry/object-indexing/overview.md · Documentation | Indexing > Overview · copied 2026-11-28 · 23 lines
