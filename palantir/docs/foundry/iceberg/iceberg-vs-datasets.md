---
title: "Documentation | Iceberg tables > Iceberg tables & Foundry datasets"
source_url: "https://www.palantir.com/docs/foundry/iceberg/iceberg-vs-datasets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Iceberg tables & Foundry datasets

[Iceberg tables](/docs/foundry/iceberg/overview/) and [datasets](/docs/foundry/data-integration/datasets/) are both resource types which allow you to represent tabular data in Foundry. Iceberg tables offer interoperability with the broader Iceberg ecosystem along with capabilities such as row-level edits and changelogs, while datasets currently support a wider set of Foundry features.

## Benefits of Iceberg tables

The following benefits of Iceberg tables are currently available in Foundry:

* **Interoperability:** Open Iceberg format means third-party tools can more easily read and write Palantir Iceberg tables.
* **Compaction:** Support for [compaction](/docs/foundry/iceberg/maintenance-page/) without affecting incremental reads.
* **Row edits:** Support for `DELETE`, `UPDATE`, and `MERGE INTO` statements, which allow you to conditionally modify rows without the need to re-snapshot.
* **Changelogs:** [Incrementally consume](/docs/foundry/iceberg/changelogs/) row deletions and updates.
* **Enriched table history:** Enhanced history view surfacing Iceberg [table metadata ↗](https://iceberg.apache.org/spec/?h=metadata#table-metadata).

The interface for viewing Iceberg table history can be seen in the following screenshot:

![The Iceberg table history view in the dataset application.](/docs/resources/foundry/iceberg/iceberg-table-ui.png)

## Foundry functionality not available for Iceberg tables

Certain Foundry features are not currently supported for Iceberg tables, including:

* [Foundry views](/docs/foundry/data-integration/views/) ([Iceberg views ↗](https://iceberg.apache.org/view-spec/) are also not supported)
* [Restricted views](/docs/foundry/security/restricted-views/)
* [Streaming](/docs/foundry/data-integration/streams/)
* [Time series syncs](/docs/foundry/time-series/time-series-syncs/)
* [Projections](/docs/foundry/optimizing-pipelines/projections-overview/)
* [Object materializations](/docs/foundry/object-edits/materializations/)

## Granular access controls

The supported approach to granular access controls depends on where users access the data:

* **In the Ontology:** Object types backed by Iceberg tables can use [object and property security policies](/docs/foundry/object-permissioning/object-security-policies/) for row-level and column-level access control. Support for these policies on Iceberg-backed object types may not be available on your enrollment. Contact Palantir Support to request access.
* **At the table level:** Iceberg tables cannot directly back [restricted views](/docs/foundry/security/restricted-views/). If you need row-level access control outside the Ontology, create a Foundry dataset that reads from the Iceberg table, then create the restricted view from that dataset.

Iceberg tables also support markings for table-wide access controls. See [Markings on Iceberg tables](/docs/foundry/iceberg/markings/).

## Marketplace support

You can package managed Iceberg tables into [Marketplace products](/docs/foundry/foundry-devops/create-products/) and [install those products](/docs/foundry/marketplace/install-product/) into a target environment. Each installed table must use the same [storage type](/docs/foundry/iceberg/storage/) as the packaged table: Foundry-managed storage or bring-your-own-bucket (BYOB) storage. For example, a table using Foundry-managed storage cannot be installed as a table using BYOB storage, and vice versa.

## Notable differences between Iceberg tables and Foundry datasets

The following differences in behavior between Iceberg tables and Foundry datasets are important to note.

* **Ontology primary keys:** Incremental datasets can update objects by appending rows with existing primary keys in separate transactions. Iceberg tables used as Ontology datasources must keep primary keys unique across their current contents. See [Iceberg table datasources](/docs/foundry/object-indexing/funnel-batch-pipelines/#iceberg-table-datasources) for indexing behavior and migration guidance.
* **Default branches:** Iceberg's main branch is called `main`, whereas Foundry's main branch is called `master`. In Foundry's integration with Iceberg, `main` and `master` are treated as the same, which means a Foundry job running on `master` will write to an Iceberg table's `main`. See [Branching](/docs/foundry/iceberg/branching/) for details on how Foundry isolates schema changes per branch.
* **Markings:** A marking inherited by any retained Iceberg snapshot can prevent users who do not satisfy that marking from reading the entire table, including otherwise unmarked branches. Dataset marking enforcement is scoped more narrowly to the requested view. See [Markings on Iceberg tables](/docs/foundry/iceberg/markings/) for details and guidance on unmarking workflows.
* **Automatic schema evolution:** Iceberg table schema evolution is not always automatic. Certain workflows, such as table replaces, evolve the table's schema automatically; however, others require explicit schema evolution commands or settings, such as `ALTER TABLE`. When writing through Foundry's transforms APIs and Pipeline Builder, Foundry uses table replaces when running non-incrementally to handle this for you. Other workflows, such as incremental schema evolution, may fail and require manual resolution. See the [Apache Iceberg documentation on schema evolution ↗](https://iceberg.apache.org/spec/#schema-evolution) for details.

## Iceberg terminology disambiguation

Iceberg introduces terms that do not always have direct equivalents in Foundry:

| Iceberg term | Meaning | Foundry disambiguation |
| --- | --- | --- |
| [Table metadata ↗](https://iceberg.apache.org/spec/#table-metadata) | Metadata describing the structure, schema, and state of an Iceberg table. | Foundry also tracks metadata for tables and datasets across all formats, but this metadata is managed internally by Foundry services. For Iceberg tables, Foundry exposes the native Iceberg metadata explicitly as a JSON file via the Iceberg catalog. |
| [Snapshots ↗](https://iceberg.apache.org/spec/#snapshots) | A record of the table's state at a specific point in time. Iceberg creates a new snapshot with every data modification. | An Iceberg snapshot is roughly equivalent to a Foundry [transaction](/docs/foundry/data-integration/datasets/#transactions). However, Foundry also uses the term ["snapshot"](/docs/foundry/data-integration/datasets/#snapshot) differently: in Foundry, a "snapshot" refers to a transaction that fully replaces all data in a dataset, while an Iceberg snapshot captures all types of data operations, including incremental changes. See [Iceberg snapshot types](/docs/foundry/iceberg/snapshots/#snapshot-types) for a complete disambiguation of Foundry catalog dataset transaction types and Iceberg snapshot types. |
