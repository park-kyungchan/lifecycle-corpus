---
title: "My ontology indexing costs are high. What can I do to decrease them?"
source_url: "https://community.palantir.com/t/7178"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-09-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ca8a6991351342a3b221558d2b59e086a002162287eeb61391130ab585c132d9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 7 regular posts); usernames omitted."
---
# My ontology indexing costs are high. What can I do to decrease them?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-09-04T14:10:05.630Z updated=2026-09-04T14:10:05.630Z -->

Hi all, after seeing quite a few Funnel syncs, wanted to share some strategies for decreasing Funnel costs. Curious for what has worked best for you!

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-09-04T14:10:22.623Z updated=2026-09-04T14:26:08.335Z -->

Before going any further, it can be helpful to understand how Funnel indexing works. [Here](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines) are some docs on the process. In short, a Funnel batch pipeline has four stages. Steps 2–4 scale with *changed rows*. Step 1 is the one that scales with *how the data arrives*.

1. Changelog – Funnel computes the data difference for each datasource and writes it to an internal (user-inaccessible) changelog dataset as `APPEND` transactions.

2. Merge changes – changelog rows plus any recent user edits from Actions are joined on the object type’s primary key.

3. Indexing – one job per object database converts merged rows into index files.

4. Hydration – the object database (OSv2) downloads index files onto its search node disks; this is the last step before the data is queryable.

Now, on some more general Funnel cost reduction strategies, I’ll start with easiest and most common (from my experience), then get to a few more in depth options:

1. **Sync the data less frequently.** This one may seem obvious, but it’s important to analyze if you really need the data on the cadence it’s currently syncing at. What would the business impact of decreasing the frequency be? Most of the time, a 3am schedule is unnecessary and wasteful.

2. **Reduce the number of rows that have any changes.** The changelog stages “incrementalizes” everything for all stages downstream, meaning if 1% of rows change then all downstream stages (merge changes, indexing, hydrating) are super quick. If a single column changes on every single row, then all downstream stages have to reprocess 100% of the data, costing significantly less - which then also has a chain reaction effect of causing much more frequent background replacement pipeline refreshes to rebalance the shard indexes. Some common pitfalls: a current timestamp / date column that changes on every row on every run, or **an array of strings that is non deterministically sorted** (this is a massive one, you need to sort every “collect distinct” array to avoid this for example).

3. **Shrink the object itself**. Indexing compute is driven by number of records, number of properties per object, and size of each property — a large text property costs much more to analyze and index than a numeric one ([Compute usage: Ontology indexing](https://rm-demo.palantirfoundry.com/docs/foundry/ontologies/compute-usage#drivers-of-usage-for-ontology-indexing)). Dropping unused properties and moving big blobs of text out of frequently-reindexed object types is often a faster win than restructuring for incrementally.

4. **Consider switching automates from live monitoring.** Automates which are set to “live monitoring” have a separate indexing job, and may drive additional cost. If your object is used anywhere in a non-deleted automate (**even if the automate is paused**), then it will be indexed an additional time at extra cost. If you can switch those automates to running on a schedule then you can eliminate up to half of your Funnel cost for that object. Note the [automate performance best practices](https://www.palantir.com/docs/foundry/automate/performance-best-practices#condition-configuration-lever-1) as well.

5. **Consider moving away from streaming object types.** Funnel streaming pipelines are [always-on,](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines) cannot be cancelled by users. If you do not need data at a very low latency, this might be unnecessarily costly.

6. **Use incremental/cdc/iceberg.** If you are constantly snapshotting your data, it’s worthwhile to consider if an incremental approach to changes in data would be possible. There are several different potential flavors to this, and each of them could probably use their own post, but I’ll go through a couple basics below. CDC/Iceberg in particular both contain their own nuances and complex set of tradeoffs.

  1. **Snapshot** - What happens: each build replaces the entire dataset view with a new set of files. Funnel then has to read the full new view and diff it against prior state to produce the changelog, so the changelog stage’s cost scales with total dataset size on every single run, even if nothing changed. Only the diff flows through merge/index/hydrate. If >80% of rows change in a given transaction, you will get a full re-index.

  2. **Incremental** - The datasource receives APPEND transactions containing only new or changed rows. Funnel’s changelog stage therefore only needs to read the newly added files rather than the entire dataset—this is where the actual cost savings occur. OSv2 resolves object state using a “most recent transaction wins” strategy: if a primary key appears in multiple transactions, the row from the latest transaction is written to the Ontology. In theory, the only performance difference between snapshot and incremental processing is the cost of the changelog stage. Once that stage has “incrementalized” the input, every downstream stage processes only the changes. For example, if just 1% of rows change, all downstream stages should complete very quickly.

7. **Use [multi-dataset backed objects](https://www.palantir.com/docs/foundry/object-permissioning/multi-datasource-objects) (MDOs).** Objects can be backed by multiple datasources. This can be really helpful if you have some properties which update very frequently (ie inventory quantities updating hourly) and others updating very infrequently (ie plant location). However, MDOs cannot be used with [object security policies](https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies), so you must use restricted views for any granular policies, which can fragment your security controls. It also can mean splitting up your pipeline, which can be a time consuming exercise.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2026-09-07T08:18:48.587Z updated=2026-09-07T08:18:48.587Z -->

Correct - You can look at [https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines#incremental-and-full-reindexing](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines#incremental-and-full-reindexing) for more details.

The main thing to make sure, is to not have any duplicated primary key **in a given transaction** (otherwise, there is no way to know which record takes precedence over each other)
