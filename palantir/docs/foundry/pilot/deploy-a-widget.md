---
title: "Documentation | How-to guides > Deploy a custom widget"
source_url: "https://www.palantir.com/docs/foundry/pilot/deploy-a-widget/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Deploy a custom widget

Deploying a widget set differs from [deploying an application](/docs/foundry/pilot/deploy-an-application/). A widget does not require an application-specific subdomain and does not use a Developer Console application. Instead, Pilot publishes your widget to the Widget Registry as a versioned release, which you can embed in a Workshop application.

Before deployment, merge code changes into the repository's default code branch.

## Implement ontology entities

If your widget only references entities that already exist in the deployed ontology, you can skip this step.

If Pilot proposed new or modified ontology entities while building your widget, promote them to `Main` first using Global Branching. See [Implement ontology entities](/docs/foundry/pilot/deploy-an-application/#1-implement-ontology-entities).

## Generate and install the SDK

Open your widget set in Pilot and select **Deploy** in the top-right corner of the workspace. In the deployment checklist on the left, expand **Generate SDK** to check whether the widget SDK exists, is current, and is installed.

1. Complete any required Ontology deployment first.
2. Select **Generate SDK**, **Update SDK**, or **Regenerate SDK**, as prompted.
3. Wait for generation to succeed.
4. Use **Install** or **Upgrade to latest** if the generated version is not installed.

![The widget deployment checklist shows the generated SDK installed and on the latest version.](/docs/resources/foundry/pilot/pilot-tutorial-widget-sdk.png)

The SDK must reflect the deployed Ontology definitions used by the widget. After merging new definitions, update the SDK before relying on CI. A working local preview does not prove that the production SDK exports the new entities. If the panel reports **Widget SDK installed** and **On latest**, no separate install action is required.

## Pass CI checks

Complete **Pass all CI checks**. Generate or update deployment files if requested, commit pending changes, and resolve failed checks.

On a protected code branch, generate or update files on a new branch, review the proposal, and merge it before returning to deployment.

![The deployment checklist shows the widget SDK and uncommitted changes that must be resolved before release.](/docs/resources/foundry/pilot/pilot-deploy-widget.png)

## Tag and release

From the **Deploy** view, tag a release to publish a new version of your widget set. Tagging triggers Foundry CI to build the widget set and publish the version to the Widget Registry. For the underlying publishing mechanics and how versions are calculated, see [Publish a widget set](/docs/foundry/custom-widgets/publish/).

:::callout{theme="success"}
Publishing a new version does not change existing usages of the widget. A Workshop application continues to use the version it was configured with until you update it to the new version.
:::

## Embed the widget in Workshop

Once your widget set is published, add the widget to a Workshop application and configure its parameters and events. See [Embedding a widget in Workshop](/docs/foundry/custom-widgets/embedding-in-workshop/).

Check the widget's dimensions in **Display**. A widget that fills its container may need **Row height** set to **Flex** or **Absolute** instead of **Auto (max)**. See [Auto sizing](/docs/foundry/custom-widgets/auto-sizing/).

If widget **Dev mode** is active, pause or stop it before verifying the published version. Selecting a release alone does not disable your personal development override.

## Release updates

To ship changes, continue iterating in the **Editor** view, then return to the **Deploy** view and tag a new release. The new version is published to the Widget Registry, and you can update your Workshop application to use it.
