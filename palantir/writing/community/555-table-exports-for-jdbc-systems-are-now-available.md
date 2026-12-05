---
title: "Table exports for JDBC systems are now available"
source_url: "https://community.palantir.com/t/555"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6a57054c19ad2343c7b4d19a194b546f790b07ce4f4aa6a6a30dab91610c3321"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 2 regular posts); usernames omitted."
---
# Table exports for JDBC systems are now available

---

<!-- post 1 group=Palantirians admin=True moderator=True created=2024-06-28T04:04:05.028Z updated=2024-06-28T04:04:05.028Z -->

## [Table exports for JDBC systems are now available](https://www.palantir.com/docs/foundry/announcements/2024-06/#table-exports-for-jdbc-systems-are-now-available)

Datasets can now be exported to external JDBC systems using [table exports](https://www.palantir.com/docs/foundry/data-connection/export-overview/#table-exports) in Data Connection. Table exports introduce a new user experience for configuring exports of tabular data through an intuitive interface, a rich export mode selection, and the ability to explore the target system to configure the export. Table exports will work with [custom JDBC systems](https://www.palantir.com/docs/foundry/data-integration/jdbc-sources/) configured with both direct connection and agent runtimes.

### Export modes

Table exports support six distinct export modes to accommodate your unique requirements:

- **Efficiently mirror dataset to external table (*recommended*):** The external table will always match what you see in the Foundry dataset.

- **Full dataset without truncation:** Always export a snapshot of the entire view of the Foundry dataset, without truncating the external table first.

- **Full dataset with truncation:** Truncate (drop) the target table, then export a snapshot of the full current dataset view.

- **Export incrementally:** Exports *only* unexported transactions from the current view without truncating the target table.

- **Export incrementally with truncation:** Truncate (drop) the target table, then export only transactions from the current view that have not previously been exported.

- **Export incrementally and fail if not `APPEND`:** Exports only unexported transactions from the current view, failing if there is a `SNAPSHOT`, `UPDATE`, or `DELETE` transaction (after the first run).

Learn more about the [details of each export mode](https://www.palantir.com/docs/foundry/data-connection/export-overview/#export-mode) in our documentation.

[![tej1-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/0e88358c60e51195b191ac7ae6156c5e5569192f_2_690x419.png)tej1-11506×915 78 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0e88358c60e51195b191ac7ae6156c5e5569192f.png)

*Example of an export mode selection in Data Connection.*

### Explore target systems

For a dataset to be exported, its schema *must* match the schema of a table on the target system. To help you configure the correct table, a source explorer is available to navigate all schemas and tables available on the target source.

[![tej2-1](https://canada1.discourse-cdn.com/palantir/optimized/1X/3e168d3de7a8222c43dbfbcff6ba2f352a509c0a_2_690x471.png)tej2-1790×540 74.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/3e168d3de7a8222c43dbfbcff6ba2f352a509c0a.png)

*Example of a source exploration dialog.*

### Migrate from export tasks

The addition of table exports is intended to replace the usage of the now sunsetted [export tasks](https://www.palantir.com/docs/foundry/data-connection/export-tasks/) to export tabular data, and every user of export tasks is encouraged to migrate to table exports. Learn more about the [differences between Data Connection exports and export tasks](https://www.palantir.com/docs/foundry/data-connection/export-overview/#exports-vs-export-tasks), and learn how to [migrate your workflows](https://www.palantir.com/docs/foundry/data-connection/export-overview/#migrating-from-export-tasks-to-table-exports).

### What’s next on the development roadmap?

Currently, table exports are only available for [custom JDBC sources](https://www.palantir.com/docs/foundry/data-integration/jdbc-sources/#jdbc-sources). We plan to expand support for more connector types in the near future.
