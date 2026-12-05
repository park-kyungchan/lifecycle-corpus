---
title: "Documentation | Data Connection > Compute modes"
source_url: "https://www.palantir.com/docs/foundry/data-connection/compute-modes/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Compute modes \[Beta]

Data Connection supports two compute modes for syncs:

* **Job compute:** Runs the sync as an individual job. Long-running syncs require scheduled restarts when compute expires.
* **Continuous compute:** Runs the sync on a managed [compute module](/docs/foundry/compute-modules/overview/). This mode minimizes interruptions to provide high availability when the underlying compute is replaced or updated.

## Continuous compute

:::callout{theme="neutral" title="Beta"}
Continuous compute is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development. Contact Palantir Support to enable continuous compute on your enrollment.
:::

Use continuous compute for supported long-running syncs where gaps in ingestion affect your workflow. Data Connection replaces the compute automatically before it expires. You continue to configure and operate the sync in Data Connection.

### Supported sync types

Continuous compute supports certain streaming syncs on [Foundry worker](/docs/foundry/data-connection/core-concepts/#foundry-worker) sources. Availability depends on the connector and sync type; contact Palantir Support to confirm availability for your sync.

Continuous compute has the following requirements:

* The source uses Foundry worker.
* The sync writes to the `master` branch of its output dataset.
* You have the [permissions](/docs/foundry/data-connection/permissions/) required to configure the sync and edit the source.

### Enable continuous compute

The **Compute mode** selector appears only for [supported sync types](#supported-sync-types), when Palantir Support has enabled continuous compute on your enrollment and the source uses Foundry worker. The selector is hidden for agent worker sources.

Choose **Continuous compute** in the **Compute mode** section when creating a supported sync. Complete the connector configuration, create the sync, and start it from its **Overview** tab.

For an example of the creation workflow, see [Set up a streaming sync](/docs/foundry/data-connection/set-up-streaming-sync/).

#### Change an existing sync

You can change the compute mode of an eligible existing sync from its **Configuration** tab:

1. Open the sync in Data Connection and select **Configuration**.
2. Under **Compute mode**, select **Continuous compute**, review the warning about stopping the sync, then select **Save**.
3. Return to **Overview** and select **Start** to resume ingestion, or wait for the next scheduled run if the sync has a schedule.

Changing compute mode stops a running sync. To switch back to job compute, follow the same steps but select **Job compute**.

### Compute management

Each sync that uses continuous compute runs in a [compute module](/docs/foundry/compute-modules/overview/) that Data Connection creates and manages, including its configuration and image version.

Manage the sync through its **Configuration** tab in Data Connection. You do not need to directly configure the compute module or manage its image version yourself.

### Monitor and troubleshoot

Check the sync's **Overview** tab and its output to confirm that ingestion is progressing. A running compute module alone does not confirm that records are arriving from the source.

If you encounter an issue:

* **Continuous compute is unavailable:** Confirm that Palantir Support has enabled continuous compute on your enrollment and that the source uses Foundry worker. Agent worker sources do not show the **Compute mode** selector. Contact Palantir Support to enable the feature or confirm whether your sync type is supported.
* **The sync stopped after changing compute mode:** Start the sync from **Overview**, or allow its schedule to start the next run.
* **The sync is running but data is not arriving:** Check the source connection and sync configuration. See [Troubleshoot syncs](/docs/foundry/data-connection/syncs-troubleshooting/) for common connection and ingestion errors.
* **The compute module fails to start or repeatedly restarts:** Contact Palantir Support with the source and sync resource identifiers, the approximate time of the issue, and any displayed errors. For information about compute diagnostics, see [Compute module replica status](/docs/foundry/compute-modules/debugging/).
