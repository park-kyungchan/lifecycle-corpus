---
title: "Documentation | Data Connection > Migrate to Foundry worker"
source_url: "https://www.palantir.com/docs/foundry/data-connection/migrate-to-foundry-worker/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Migrate to Foundry worker

:::callout{theme="warning" title="Legacy"}
Agent worker is in the [legacy](/docs/foundry/platform-overview/development-life-cycle/) phase of development. Foundry worker is the recommended way to run all data connection sources. Learn about the [benefits of Foundry worker](/docs/foundry/data-connection/foundry-worker-vs-agent-worker/#benefits-of-foundry-worker).
:::

Existing agent-based sources should be migrated to a Foundry worker whenever possible. Use either a [direct connection](/docs/foundry/data-connection/architecture/#foundry-worker-with-direct-connection-policies) for systems accessible from Foundry, or an [agent-proxy connection](/docs/foundry/data-connection/architecture/#foundry-worker-with-agent-proxy-policy) for sources hosted on separate networks.

:::callout{theme="success"}
If you encounter any issues migrating from agent worker to Foundry worker, you may revert to your previous connection settings within 30 days.
:::

## Prerequisites

Before starting the migration, ensure the following:

* You have at least one healthy agent assigned to the source that can supply source secrets, certificates, and, if applicable, JDBC drivers.
* You have the required permissions to create egress policies. To create new egress policies, you must have access to the workflow titled `Manage network egress configuration` in [Control Panel](/docs/foundry/administration/control-panel/), which is granted to the `Information Security Officer` role.

## Migration steps

To perform a migration to a Foundry worker, follow the steps below:

1. Navigate to **Connection settings > Connection details** and select **Compute: Agent worker**. This opens a dialog where you can select **Migrate to Foundry worker**.

<img alt="The connection details page showing the Compute type set to Agent worker with a Migrate to Foundry worker button." src="./media/switching-source-worker-1.png">

2. Review the migration overview. The walkthrough dialog explains the steps involved and confirms that the process is reversible. Select **Continue** to proceed.

<img alt="The start step of the migration wizard showing an overview of benefits and reversibility." src="./media/switching-source-runtime-1.png">

3. Choose a representative agent. Select a healthy agent currently assigned to the source. The selected agent is used to copy secrets and certificates to Foundry and to suggest required egress configuration based on the agent's current setup. You must acknowledge that secrets on the selected agent will be saved to Foundry.

<img alt="The select agent step of the migration wizard showing available agents and a secrets acknowledgment checkbox." src="./media/switching-source-runtime-2.png">

4. Copy certificates to the source. With Foundry worker, certificates must be applied directly to the source rather than to the agent. Select the certificates from the representative agent that should be transferred to your data source. If no certificates are found on the agent, you can skip this step.

:::callout{theme="warning"}
Migration only discovers certificates configured on the agent through the Data Connection agent UI. Any required certificates configured directly on the agent host must be added to the source manually.
:::

<img alt="The copy certificates step of the migration wizard showing certificates available for transfer." src="./media/switching-source-runtime-3.png">

5. (Optional) Configure a JDBC driver if required by the source type. Select a driver from the representative agent to use with the Foundry worker.

<img alt="The configure driver step of the migration wizard showing available JDBC drivers." src="./media/switching-source-runtime-4.png">

6. Add egress policies. Configure [direct connection](/docs/foundry/administration/configure-egress/#direct-connection-egress-policies) or [agent proxy](/docs/foundry/administration/configure-egress/#agent-proxy-egress-policies) egress policies to define how the Foundry worker should reach your source systems.

<img alt="The add egress policies step of the migration wizard showing suggested network egress policies." src="./media/switching-source-runtime-5.png">

7. Review the confirmation step. Before completing the migration, acknowledge the following:

   * All running jobs (syncs, exports, tasks) will be terminated as part of the migration. Scheduled jobs will run in Foundry on the next scheduled run, but unscheduled jobs must be manually restarted.
   * You have 30 days to revert to your previous configuration, if necessary.

   Select **Migrate** to complete the process.

<img alt="The confirmation step of the migration wizard showing job termination and revert acknowledgment checkboxes." src="./media/switching-source-runtime-6.png">

## Switch manually

If you prefer not to use the guided migration wizard, you can select **Switch to Foundry worker manually** from the migration dialog. When switching manually, credentials must be re-entered, as the automated secret transfer from the agent is not performed.

## Revert to agent worker

For 30 days after a migration, you can revert the source to its previous agent worker configuration:

1. Navigate to **Connection settings > Connection details** on the migrated source.
2. In the **Compute** dropdown, select **Agent worker > Revert**.
3. In the **Revert source to Agent worker** dialog, acknowledge that:
   * All connection settings, including credentials, will be reverted to the state before migration. Any changes made since will be lost.
   * Unscheduled jobs (syncs, exports, tasks) will need to be restarted manually. Scheduled jobs will use the pre-migration connection settings on their next scheduled run. Jobs that started successfully after the migration continue running with migrated settings until completion.
4. Select **Revert migration** to confirm.

If you prefer to reconfigure the source on agent worker manually rather than restoring the pre-migration settings, select **Switch to connect via Agent worker manually** from the dialog.

## Troubleshooting

This section describes situations that may occur during the migration, as well as suggested resolution steps. As a reminder, the migration is reversible for 30 days.

### `Could not resolve type id as a subtype of 'com.palantir.magritte.api.Source'`

Suggested resolution:

* This happens when a dependency required for the source cannot be found. Ensure that you have configured all required certificates, proxies, and drivers required for a particular source, then retry the migration.

### `UnknownHostException`

Suggested resolution:

* Ensure that correct egress policies are assigned to the source.
* Confirm that Foundry is able to access the endpoint that is throwing the exception.

### `Driver class not found`

Suggested resolution:

* Confirm that the correct driver is uploaded to the JDBC source.

### `PKIX path building failed`

Suggested resolution:

* Ensure that correct certificates are added to the source.
* Manually add any required certificates from the agent host’s truststores or local certificate files. They are not automatically transferred during migration.
