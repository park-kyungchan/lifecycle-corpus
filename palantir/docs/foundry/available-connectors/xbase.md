---
title: "Documentation | Available connectors > xBase"
source_url: "https://www.palantir.com/docs/foundry/available-connectors/xbase/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# xBase

<!-- BEGIN GENERATED:intro -->

The xBase connector is a [Palantir-provided driver](/docs/foundry/data-integration/foundry-provided-drivers/) for xBase.

To create a new xBase source, follow the [standard setup flow for Palantir-provided drivers](/docs/foundry/data-integration/foundry-provided-drivers/#setup), then use the sections below for xBase-specific configuration and networking. For the complete property reference, see the [official xBase driver documentation ↗](https://cdn.cdata.com/help/BXK/jdbc/pg_connectionj.htm).

<!-- END GENERATED:intro -->

<!-- BEGIN GENERATED:capabilities -->

:::callout{theme="neutral" title="Beta"}
The xBase connector is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

## Supported capabilities

| Capability | Status |
|---|---|
| Exploration | 🟡 Beta |
| Batch syncs | 🟡 Beta |
| Incremental | 🟡 Beta |
| [Table exports](#table-exports) | 🟡 Beta |

<!-- END GENERATED:capabilities -->

<!-- BEGIN GENERATED:configuration -->

## Configuration

The properties below are mandatory or recommended.

| Property | Required? | Description | Default |
|---|---|---|---|
| [`DataSource` ↗](https://cdn.cdata.com/help/BXK/jdbc/RSBXbase_p_DataSource.htm) | Mandatory | The path to the folder containing the .dbf files. | `C:\MyData` |

<!-- END GENERATED:configuration -->

<!-- BEGIN GENERATED:table-exports -->

## Table exports

This connector supports table exports. Learn how to [set up a table export](/docs/foundry/data-connection/export-overview/#table-exports).

<!-- END GENERATED:table-exports -->
