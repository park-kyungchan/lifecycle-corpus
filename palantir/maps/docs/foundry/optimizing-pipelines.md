Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/optimizing-pipelines

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/optimizing-pipelines/apply-spark-profiles.md · Documentation | Spark > Apply Spark profiles · copied 2026-12-05 · 102 lines
  - 22 Transforms profile syntax · 26 › Python · 44 › Java · 86 › SQL
- palantir/docs/foundry/optimizing-pipelines/debug-job.md · Documentation | Debugging pipelines > Debug a failing job · copied 2026-12-05 · 59 lines
  - 13 Suggested workflow · 25 Compare jobs · 31 › Comparison Summary · 37 › Input Changes · 43 › Code Changes · 49 Hanging builds · 55 AI error enhancer (AIP)
- palantir/docs/foundry/optimizing-pipelines/debug-pipeline.md · Documentation | Debugging pipelines > Debug a failing pipeline · copied 2026-12-05 · 150 lines
  - 15 Prerequisite knowledge · 26 Debugging framework overview · 43 Problem category classification · 58 › Steps to issue resolution by category of problem: · 85 › Identifying change in your pipeline · 101 › Tools · 136 Identifying platform issues
- palantir/docs/foundry/optimizing-pipelines/debug-stream.md · Documentation | Debugging pipelines > Debug a failing stream · copied 2026-12-05 · 93 lines
  - 13 Types of failures · 21 › Immediate failures · 29 › Transient failures · 33 › Persistent failures · 39 Common debugging workflows · 43 › Check streaming cluster logs · 47 › Check pipeline logic · 51 › Check input data · 55 › Check stream details · 65 Retrieve stream logs · 79 Stream errors · 81 › Job repeatedly fails with unrecoverable error
- palantir/docs/foundry/optimizing-pipelines/hive-style-partitioning.md · Documentation | Hive-style partitioning > Overview · copied 2026-12-05 · 103 lines
  - 21 Configuration of hive-style partitioning · 31 › Python transforms example of hive-style partitioning · 48 › Java transforms example of hive-style partitioning · 78 Advanced `repartitionByRange` usage
- palantir/docs/foundry/optimizing-pipelines/managed-profiles.md · Documentation | Spark > Managed profiles · copied 2026-12-05 · 53 lines
  - 13 Eligibility criteria · 24 How profiles are recommended · 28 › Resource calculations · 32 › Local mode optimization · 47 Enabling managed profiles
- palantir/docs/foundry/optimizing-pipelines/native-acceleration.md · Documentation | Spark > Native acceleration · copied 2026-12-05 · 75 lines
  - 17 Build analysis · 53 Implementation and architecture of native acceleration · 65 Why is native acceleration faster? · 73 Memory configuration considerations for native acceleration
- palantir/docs/foundry/optimizing-pipelines/overview.md · Documentation | Optimizing and debugging pipelines > Overview · copied 2026-12-05 · 20 lines
- palantir/docs/foundry/optimizing-pipelines/projections-advanced.md · Documentation | Dataset projections > Advanced details · copied 2026-12-05 · 97 lines
  - 30 Projection datasets · 38 Projection builds · 46 › Spark profiles · 50 › Costs · 55 Projection compaction · 61 Projection query planning · 65 › Choosing projections · 86 Retention
- palantir/docs/foundry/optimizing-pipelines/projections-overview.md · Documentation | Dataset projections > Overview · copied 2026-12-05 · 109 lines
  - 22 Use cases · 32 › Filter on a list of columns · 69 › Join on a set of columns · 81 › Join projected and non-projected datasets · 95 › Aggregate on a pre-specified set of columns · 99 › Read from incremental pipelines · 107 › Query uploaded data
- palantir/docs/foundry/optimizing-pipelines/projections-setup.md · Documentation | Dataset projections > Set up a projection · copied 2026-12-05 · 99 lines
  - 13 Enable projections for your dataset · 33 Navigate to the Projections tab · 39 Open the creation dialog · 45 Choose the projection columns · 53 Choose the projection type · 66 Create the projection · 74 Set up a build · 89 (Optional) Build the projection
- palantir/docs/foundry/optimizing-pipelines/projections-vs-hive-style-partitioning.md · Documentation | Dataset projections > Comparison with hive-style partitioning · copied 2026-12-05 · 39 lines
  - 19 Automatic compaction · 23 Immediate usability · 27 Data content constraints · 31 Suitability for high-cardinality columns · 35 Supported consumers
- palantir/docs/foundry/optimizing-pipelines/spark-concepts.md · Documentation | Spark > Core concepts · copied 2026-12-05 · 105 lines
  - 11 Introduction to Spark · 40 Tuning Spark profiles · 50 › When to modify your Spark profile from the default · 79 Recommended best practices · 81 › For administrators · 89 › For adjusting Spark profiles
- palantir/docs/foundry/optimizing-pipelines/spark-optimization.md · Documentation | Spark > Spark optimization · copied 2026-12-05 · 448 lines
  - 13 Basic optimization · 23 › Reduce the data volume · 36 › Why reducing data volume matters · 56 › Blind optimization · 74 › Clean data · 78 Advanced optimization · 99 › Basic partitioning: Coalesce (changing partition count) · 117 › Basic partitioning: Repartition by value · 149 › Hash partitioning (bucketing and sorting) · 301 › Hive partitioning · 391 › Joins · 437 › Splitting the transform
  - 441 › Increase resources
- palantir/docs/foundry/optimizing-pipelines/spark-profiles-reference.md · Documentation | Spark > Spark profiles reference · copied 2026-12-05 · 221 lines
  - 16 Driver cores · 22 Driver memory · 32 Executor cores · 38 Executor memory · 44 Executor memory overhead · 50 Number of executors · 58 Dynamic allocation · 66 Adaptive query execution · 80 Number of cores per task · 86 Arrow · 96 Kubernetes · 104 Column statistics · 108 Profile table
- palantir/docs/foundry/optimizing-pipelines/spark-ui.md · Documentation | Spark > Spark UI · copied 2026-12-05 · 47 lines
  - 17 Viewing Spark UI · 27 Spark UI in Foundry usage · 31 › SQL execution · 43 › Context warming
- palantir/docs/foundry/optimizing-pipelines/troubleshoot-ooms.md · Documentation | Debugging pipelines > Troubleshoot out-of-memory errors · copied 2026-12-05 · 35 lines
- palantir/docs/foundry/optimizing-pipelines/troubleshoot-schedules.md · Documentation | Debugging pipelines > Troubleshooting schedules · copied 2026-12-05 · 74 lines
  - 11 › Scheduler metrics page · 21 › Scheduled builds are failing · 29 › Scheduled builds were ignored · 39 › Schedule builds a subset of datasets · 47 › Schedule was not triggered · 55 › Schedule retries differ from configured · 59 › Schedule is failing with JobSpecInputsTrashed or JobSpecOutputsTrashed, or Data Lineage warns that some datasets are trashed · 68 › Scheduler permissions
- palantir/docs/foundry/optimizing-pipelines/understand-compute.md · Documentation | Spark > Understand compute usage · copied 2026-12-05 · 22 lines
- palantir/docs/foundry/optimizing-pipelines/understand-spark-details.md · Documentation | Spark > Understand Spark details · copied 2026-12-05 · 121 lines
  - 13 Getting to Spark details · 28 Overview tab · 37 › High-level job metrics · 59 › Stage execution timeline and inter-stage dependencies · 73 › Task concurrency chart · 90 › Stage details · 109 Executors tab
- palantir/docs/foundry/optimizing-pipelines/usage-optimization.md · Documentation | Optimizing pipelines > Usage optimization · copied 2026-12-05 · 198 lines
  - 11 Foundry usage optimization best practices · 17 › When to optimize · 34 › General best practices · 44 Step 1: Understand the components of Foundry usage · 50 › 1. Foundry compute · 68 › 2. Ontology volume · 78 › 3. Foundry storage · 96 Step 2: Understanding how to track Foundry usage · 102 Step 3: Set up Projects to be able to track Foundry usage
  - 104 › Projects and the Resource Management application · 108 › Recommended Project structure for tracking Foundry usage · 112 › Permissions · 116 Step 4: Resource queues · 120 Step 5: Incremental pipelines · 124 › Snapshot transaction · 132 › Append transaction · 136 Step 6: Manage schedules · 144 › Eliminating duplicate schedules · 152 › Eliminating unnecessary schedules
  - 166 Step 7: Optimize Spark
