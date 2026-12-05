---
title: "Documentation | Filtering and selection > User Select"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/user-select/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# User Select

Use the **User Select** widget for selection of user(s) through a single or multi-select dropdown menu.

<img src="./media/widgets-user-select.png" alt="User Select widget example." width="300">

## Configuration options

* **Label:** Set an optional label for the widget to display text above the dropdown menu.
* **Placeholder:** Set optional placeholder text to display in the widget’s empty selection state
* **Selected user(s):**
  * If the selection is set to ‘Single’, the widget will be displayed as a single-select dropdown menu.
    * **Output variable:** The output variable of the widget that stores the user’s selected option. If the selection is set to ‘Single’, the output variable will be a string variable containing the ID of the selected user.
    * **Allow clear:** Toggle to enable/disable clearing of the selected dropdown menu option.
  * If the selection is set to ‘Multiple’, the widget will display as a multi-select dropdown menu.
    * **Output variable:** The output variable of the widget that stores the user’s selected option(s). If the selection is set to ‘Multiple’, the output variable will be a string array variable containing the ID(s) of the selected user(s).
  * **Specify Multipass group IDs:** Provide a string array variable of group IDs to filter users displayed in the dropdown to users in the specified groups. Viewers who can discover a specified group but cannot view its membership see a permission error. For details, refer to [Multipass group IDs permission](#multipass-group-ids-permission).

## Multipass group IDs permission

To display users from the specified Multipass group IDs, viewers must be able to discover the groups and have permission to view their membership. If a viewer cannot discover a group, this group will not contribute members to the dropdown. If a viewer can discover a group but cannot view its membership, the widget displays a permission error. When both requirements are met, only users the viewer can discover appear in the dropdown. See [Group visibility and permissions](/docs/foundry/platform-security-management/manage-groups/#group-visibility-and-permissions) for details on configuring group discovery and membership permissions.
