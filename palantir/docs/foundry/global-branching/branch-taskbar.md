---
title: "Documentation | Navigation > Branch taskbar"
source_url: "https://www.palantir.com/docs/foundry/global-branching/branch-taskbar/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Branch taskbar

The branch taskbar is incorporated in applications that integrate with Global Branching. The taskbar signals to users that they are operating in the context of a branch.

From the taskbar, you can view your active branch, switch between branches, examine modified resources, and navigate each stage of the proposal creation, review, and merging workflow.

The branch taskbar is displayed as a blue bar at the bottom of supported applications.

![Branch taskbar.](/docs/resources/foundry/global-branching/branch-taskbar.png)

In [unsupported applications](/docs/foundry/global-branching/integrations/), the taskbar is displayed as a gray bar.

## Branch selector

The branch selector facilitates switching between existing branches, including the `main` branch. It also allows for branch creation.

![Branch selector dropdown in the taskbar.](/docs/resources/foundry/global-branching/branch-taskbar-selector.png)

## Modified resource panel

The modified resource panel lets you view and navigate to all resources modified on your branch. After you create a proposal, you can also view each resource's approval policies and check statuses.

![The modified resource panel in the Global Branching taskbar lists resources changed on the branch.](/docs/resources/foundry/global-branching/branch-taskbar-resource-panel.png)

From the modified resource panel, you can also open modified resources in Workflow Lineage or Data Lineage.

## Create proposals and merge changes

The **Create proposal** option generates a proposal for the existing branch. Once created, you can navigate to it by selecting **View proposal**. When all checks have passed, the **Merge proposal** option will be enabled.
