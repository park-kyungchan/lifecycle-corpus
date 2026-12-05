---
title: "Documentation | Workflow Lineage > Manage security"
source_url: "https://www.palantir.com/docs/foundry/workflow-lineage/manage-security/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Manage security

Workflow Lineage includes tools to help you understand and manage the security policies and submission criteria in your workflow.

## View permissions with color coding

The color legend in Workflow Lineage shows both **Ontology permissions** and **Resource permissions**.

![Color legend showing Ontology and Resource permissions in Workflow Lineage.](/docs/resources/foundry/workflow-lineage/security-permissions-coloring.png)

There are two types of **Ontology permissions:**

* **Definition:** Whether the specified user can view or edit entity definitions.
* **Data and execution:** Whether the specified user can view object data or execute actions.

**Resource permissions** show a breakdown for that particular user: whether they are an owner, viewer, editor, discoverer, or have no access to the resource itself.

To check the access permissions of a specific user, enter their username into the **View as** dropdown menu for a preview.

## Remove nodes that failed to load

When nodes fail to load, select **Remove failed nodes** in the toolbar to remove them from the graph.

## Debug why a user cannot submit an action

If you want to understand why someone cannot submit an action, use **Debug permissions** within the Ontology permissions color mode.

1. Select **Debug permissions** to open the left side panel. Alternatively, select your action first, then open the **Selection details** side panel to reach the same view.
2. Under **Check action submission**, select the user in question.
3. Review the breakdown of what is required to submit the selected action.

![Debug permissions panel showing check action submission results.](/docs/resources/foundry/workflow-lineage/security-check-action-submission.png)

In the example above, the user can view the action type but does not satisfy the submission criteria.

## Highlight matching submission criteria

You can view the submission criteria for a selected action, and highlight all other actions on the graph that match those criteria.

To do this:

1. Select an action on your graph.
2. Open the **Selection details** side panel.
3. Select **Highlight matching actions** underneath **Submission criteria**.
4. View which actions match. When you are finished, select **Exit highlight mode**.

![Selection details panel showing submission criteria for the selected action.](/docs/resources/foundry/workflow-lineage/security-submission-criteria.png)

## Bulk update action submission criteria

After seeing the highlighted matching submission criteria, you can also bulk update action submission criteria to match the submission criteria of a source action. From the Workflow Lineage graph, select the actions you wish to update. Then, navigate to **Update submission criteria** from the bottom panel.

![Example of upgrading functions for a particular Workshop application.](/docs/resources/foundry/workflow-lineage/workflow-lineage-update-submission-crit.png)

On the left side of the panel, select the source action with submission criteria that you want applied to the other actions. The submission criteria of the source action can be viewed under the selected source action.

When completed, select the blue **Update x actions** button where **x** is the number of actions that will be updated. You can choose how to apply the changes:

* **Create a new branch:** Start a new branch to isolate your changes before merging to production.
* **Upgrade directly on Main:** Apply changes immediately to the main branch without creating a branch or proposal.
* **Apply to an existing branch:** If you have a branch selected in the top bar, apply the changes to that branch.

## Bulk update ontology roles on resources

:::callout{theme="neutral"}
**Edit permissions** only appears if the selected Ontology uses the legacy [Ontology roles](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles) permission model, you are not working on a branch, and every selected node is an object type, action type, or interface. If your Ontology resources are saved in projects, manage access through [project permissions](/docs/foundry/object-permissioning/ontology-permissions/) instead.
:::

You can also bulk edit [ontology role permissions](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles) on object types, action types, and interfaces by following the steps below:

1. Select one or more object types, action types, or interfaces from the selected Ontology, then right-click and select **Edit permissions** from the context menu.

![The Edit permissions option in the dropdown menu.](/docs/resources/foundry/workflow-lineage/ontology-roles-edit-permissions.png)

This will bring you to the **Edit ontology resource permissions** window, displaying the selected resources.

![The Edit ontology resource permissions dialog.](/docs/resources/foundry/workflow-lineage/ontology-roles-window.png)

2. In the **Ontology roles to grant** section, search for the group that you want to add. After selecting the role, you should see it displayed next to the selected group. <br><br>
   ![The Ontology roles to grant section with a group and role selected.](/docs/resources/foundry/workflow-lineage/ontology-roles-add.png) <br><br>

3. Confirm the action by selecting **Grant roles** in the bottom right. A dialog will appear with the prompt, `Are you sure you want to share these resources?`.

4. Select **Yes, share** to proceed. This action is immediate and cannot be undone.

![The confirmation dialog asking whether to share the selected resources.](/docs/resources/foundry/workflow-lineage/ontology-roles-confirm.png)

## View matching object security policies

You can view an object's security policies, as well as see all other objects that match or partially match those policies.

1. Select an object on your graph.
2. Open the **Selection details** side panel and go to the **Security policy** section.
3. To view the granular policy, hover over **Granular policy**.

![View matching granular security policies on objects in Workflow Lineage.](/docs/resources/foundry/workflow-lineage/security-granular-policy.png)

To see which objects on your graph fully or partially match your selected object's security policy go to the **Security policy** section in the **Selection details** side panel.

1. Select **Highlight matching actions** underneath **Security policy**.
2. View which actions match. When you are finished, select **Exit highlight mode**.
