---
title: "Documentation | Model Studio > Branching"
source_url: "https://www.palantir.com/docs/foundry/model-studio/branching/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Branching Model Studio

:::callout{theme="neutral" title="Beta"}
The Model Studio integration with Global Branching is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

Model Studio integrates with [Global Branching](/docs/foundry/global-branching/overview/), allowing you to create or change a training configuration and test it on a branch before merging the changes into `main`. You can experiment with input datasets, trainer parameters, and compute resources without changing the training configuration on `main`.

For general information about branches and proposals, see [Global Branching core concepts](/docs/foundry/global-branching/core-concepts/).

## Create or select a branch

You can set up a model studio on `main` or a global branch. Use the branch selector to choose where to configure and train your model.

To work on a global branch:

1. Open the model studio.
2. Open the branch selector in the application header. The selector is available during setup, configuration editing, and on the home page.
3. Select **Create new branch**, or select an existing branch.
4. If `main` has a configuration version and the selected branch does not, the **Add studio to Global Branch** dialog appears. Select **Add** to copy the latest configuration from `main` and switch to the branch. Select **Cancel** to remain on the current branch. Adding the configuration does not start a training run.

<img alt="The Model Studio branch menu with options to create a branch or select an existing branch." src="./media/model-studio-branch-selector.png" width="300" />

The selected branch determines which configuration and training runs you see. On the home page, switching branches keeps the current **Overview** or **Changes** tab selected. Training runs use the latest configuration on that branch and produce model versions on that branch.

## Set up a training configuration

For a new model studio, setup opens automatically. On an existing studio, select **Create new configuration** from **Overview** when no configuration is available on the selected branch or `main`.

[Choose a trainer and output model](/docs/foundry/model-studio/navigation/#set-up-a-model-studio), complete the configuration wizard, and launch a training run. This saves your configuration and starts training on the selected branch.

If the studio has configurations on other branches, setup preselects the output model from the most recent configuration. You can keep this selection, choose another model, or create a new model. Configure the inputs for your new training run.

If you open an empty branch directly and `main` has a configuration version, you can select **Edit configuration** to edit a copy of the configuration on `main`. Alternatively, select **Start training run** to copy it and start a baseline run on the selected branch. Both paths initially use the output model from `main`.

## Edit and test the configuration

To change the configuration on your branch:

1. On the **Overview** tab, confirm that the branch selector shows the branch you want to modify.
2. Select **Edit configuration** to open the [configuration wizard](/docs/foundry/model-studio/navigation/#configuration-wizard).
3. Update the trainer, [inputs](/docs/foundry/model-studio/configuration-inputs/), trainer parameters, or [compute resources](/docs/foundry/model-studio/configuration-compute-resources/).
4. In the **Output** step, keep the current output model, choose another compatible model, or create a new model.
5. Select **Start training run** to open **Review configuration**. Enter a **Version name** and optional **Description**, then select **Start training run** again to save and launch.
6. Review the run in **Recent training runs**. Select the run to open its details, then open the output model or select **View experiment** to inspect its results.

Saving creates a configuration version on the selected branch and starts a training run with that configuration. To run the same configuration again, select **Start training run**. Results may differ if the input data has changed.

To create a branch from the current configuration, open the dropdown next to **Edit configuration** and select **Edit configuration on new branch**. Model Studio copies the current branch's configuration to the new branch and opens the editor. This action is shown directly when you are on protected `main`. You can still run the existing configuration on protected `main` with **Start training run**.

## Review changes

Select the **Changes** tab to compare the configuration on `main` with the configuration on your selected branch. The comparison shows **Trainer**, **Inputs**, **Outputs**, **Parameters**, and **Resources** side by side. If `main` has no configuration version, your branch's configuration appears as additions. If the selected branch has no configuration version, there are no changes to show.

![The Changes tab comparing main with the housing-test branch, where latitude is excluded from training.](/docs/resources/foundry/model-studio/model-studio-branch-changes.png)

When your changes are ready for review, select **Create proposal** in the [branch taskbar](/docs/foundry/global-branching/branch-taskbar/) or the Global Branching application. The proposal also includes a comparison of the Model Studio configuration.

Before merging, check that:

* The configuration is up to date with `main`.
* The latest training run for the current configuration version on your branch has produced a model.
* All other checks and required approvals on the proposal are satisfied.

A run of an earlier configuration version does not satisfy the model output requirement for a newer version. If the latest run has no model output, resolve the issue and start another training run.

## Rebase the configuration

If the configuration on `main` changes, Model Studio displays a rebase message on the **Overview** and **Changes** tabs.

To rebase the configuration:

1. Select **Start rebase** in the message to open rebase mode on the **Changes** tab.
2. Review the comparison between `main` and your branch.
3. Select one of the following options to complete the rebase:
   * **Use Main branch changes:** Replace your branch configuration with the latest configuration from `main`.
   * **Keep current branch changes:** Keep your branch configuration and mark it as up to date with `main`. <br><br>
     ![The Model Studio rebase view with options to use Main branch changes or keep current branch changes.](/docs/resources/foundry/model-studio/model-studio-branch-rebase.png) <br><br>
4. Return to **Overview** and select **Start training run** to test the rebased configuration.

Rebasing does not combine individual changes. It keeps one complete configuration, either from `main` or from your branch. To combine changes from both branches, choose a configuration to keep, then use **Edit configuration** to apply the additional changes.

Either rebase option creates a new configuration version, even if you keep your current configuration. The latest run of that version must produce a model before the proposal can merge.

## Merge changes into `main`

After all proposal checks pass, select **Merge proposal** in the branch taskbar or the Global Branching application. Merging saves your branch configuration as a new configuration version on `main`. Subsequent training runs on `main` use this configuration.

To train a model on `main` with the merged configuration, use the [build options when merging a proposal](/docs/foundry/global-branching/core-concepts/#merge-a-proposal). You can also return to Model Studio and select **Main** in the branch selector. Then select **Start training run**.
