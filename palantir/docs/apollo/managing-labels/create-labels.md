---
title: "Documentation | Managing Labels > Create labels"
source_url: "https://www.palantir.com/docs/apollo/managing-labels/create-labels/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create labels

This section will walk through how to create a label. You can then apply that label to an Entity, Environment, Product Release, or Team.

To create a label, navigate to the **Labels** tab of the **Settings & Configuration** page, and select **+ Create Label** on the top right.

![The Create label button on the label settings page is highlighted.](/docs/resources/apollo/managing-labels/label-settings-page.png)

This will open a menu where you can create new labels.

In the **Details** tab you can configure the following fields:

* **Label ID**: A unique identifier that Apollo will use to reference the label. This cannot be changed later.
* **Description**: An explanation of how the label is going to be used in Apollo.
* **Suggested resource types**: The resource type that the label will be applied to. You can choose from `entity`, `environment`, and `team`, or enter another resource type like `product-release`.
* **Accepted values**: The possible values for the label. Enter a value, then select the option below to add the value.

<img src="./media/create-label-details.png" alt="The Details tab of the label creation menu." width=500>

Apollo manages permissions for labels using [role-based access control (RBAC)](/docs/apollo/core/authorization/). You can [configure RBAC for a label](/docs/apollo/core/authorization/#configure-rbac-for-a-single-label) in the **Permissions** tab.

<img src="./media/create-label-permissions.png" alt="The Permissions tab of the label creation menu" width=500>

Learn more about the [possible roles for labels](/docs/apollo/core/authorization/#roles-for-labels).
