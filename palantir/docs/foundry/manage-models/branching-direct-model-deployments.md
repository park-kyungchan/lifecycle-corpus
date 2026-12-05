---
title: "Documentation | Manage a modeling project > Branching direct model deployments"
source_url: "https://www.palantir.com/docs/foundry/manage-models/branching-direct-model-deployments/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Branching direct model deployments

[Direct model deployments](/docs/foundry/manage-models/create-a-model-deployment/) integrate with [Global Branching](/docs/foundry/global-branching/overview/), allowing you to change and test a deployment configuration and its model function on a branch before merging the changes into `main`.

For general information about branches, proposals, and rebasing, see [Global Branching core concepts](/docs/foundry/global-branching/core-concepts/).

## Build and modify a deployment configuration

Before you begin, create a direct model deployment for the model on `main`.

To configure a direct model deployment on a global branch:

1. Create or open a global branch and build a model version on that branch.
2. After the build completes, open the model on the same global branch and select the **Live deployment** tab. Foundry automatically creates a disabled branch deployment by copying the configuration from `main` and adds the deployment configuration to the global branch.
3. Edit and save the deployment configuration.
4. To test the branch deployment, select **Start deployment**.

Changes to the deployment configuration are isolated to the global branch. The configuration on `main` and other branches is unchanged until the proposal is merged.

To remove the deployment configuration from a global branch, open the [modified resource panel](/docs/foundry/global-branching/branch-taskbar/#modified-resource-panel) in the branch taskbar, open the resource menu, and select **Remove from branch**. This removes the deployment configuration from the branch proposal.

## Publish and use a model function on a branch

You can publish or update a [model function](/docs/foundry/functions/functions-on-models/) from a direct model deployment on a global branch. Foundry publishes a branch-local function version with a version suffix in the format `-branch-YYYYMMDD-HHMMSS`. To view this version, open the [model](/docs/foundry/model-integration/models/) and select **Live deployment**, then **Overview**. The version appears in the **Function** section. You can use the function version in supported applications on the same global branch, but it is not available from `main` or other branches.

Foundry only supports branch-local model function versions on global branches. A model branch that is not associated with a global branch cannot publish a branch-local function version.

For more information about branched function versions, see [Branching functions](/docs/foundry/functions/branching-functions/#direct-model-deployment-functions).

## Protect the deployment configuration

You can [protect the deployment configuration](/docs/foundry/global-branching/resource-protection-and-approval-policies/) by requiring changes on `main` to be made through a global branch and proposal. When the deployment configuration is protected, build the model on a global branch, make the deployment changes on that branch, and create a proposal to update `main`.

## Review and approve changes

After you create a proposal, the approval banner in the **Live deployment** tab shows the approval status and required reviewers. Reviewers can open a side-by-side comparison of the deployment configuration on `main` and the global branch, then approve or reject the changes. The comparison includes runtime configuration and model function settings.

![Reviewing differences between live deployment configurations on the main branch and a global branch.](/docs/resources/foundry/manage-models/live-deployment-review-changes.png)

The following checks must succeed before you can merge the proposal:

* Required approvals are satisfied.
* The deployment configuration is up to date with `main`.
* The model has been built on the global branch.
* If a model function is published, its target stable version has not already been published on `main`.

## Rebase the deployment configuration

If the deployment configuration on `main` changes after you create or rebase the global branch, the **Live deployment** tab prompts you to rebase.

To rebase the deployment configuration:

1. Select **Start rebase**.
2. Review the side-by-side comparison of the configurations on `main` and the global branch.
3. Select **Use Main branch changes** or **Keep current branch changes**.
4. Select **Finish rebase**.

![Choosing which live deployment configuration to keep while rebasing.](/docs/resources/foundry/manage-models/live-deployment-rebase-configuration.png)

Rebasing keeps one complete configuration; you cannot resolve individual fields separately. If you use changes from `main` that modify deployment sources while the branch deployment is running, select **Restart and rebase** to restart the deployment with the updated sources.

You must also rebase if the target stable version for a branch-local model function has already been published on `main`.

## Merge changes into the `main` branch

Merging the proposal applies the selected deployment configuration to `main`. If the model does not already have a direct deployment on `main`, Foundry creates one in a disabled state. Start the deployment when you are ready to use it.

If the global branch includes a model function, merging publishes the selected branch-local function configuration as a stable function version on `main`.
