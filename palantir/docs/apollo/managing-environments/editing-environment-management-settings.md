---
title: "Documentation | Managing Environments > Editing Environment management settings"
source_url: "https://www.palantir.com/docs/apollo/managing-environments/editing-environment-management-settings/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Editing Environment management settings

This section outlines various details that you can configure for an Environment. Before editing your Environment management settings, be sure that you understand the [authorization model](/docs/apollo/core/authorization/) for Environments and have a [Team](/docs/apollo/managing-teams/overview/) created that will manage this Environment.

To edit the configuration of an existing Environment, from the **Actions** dropdown select **Manage environment…**.

<img alt="Existing environments can be configured by selecting **Manage environment…** from the **Actions** dropdown" src="./media/editing-environment-details.png" width=450>

This will open the Environment management form.

<img alt="The Environment management form." src="./media/environment-details.png" width=600>

The **Environment ID** uniquely identifies each Environment. It *cannot be changed* after you create the Environment. Only lowercase letters and hyphens are allowed. The ID is used throughout Apollo to reference the Environment.

**Contact team** designates the Team that is responsible and acts as the primary point-of-contact for the Environment, although management responsibilities can be shared with other Teams set as additional teams to contact under **Advanced Settings**.

<img alt="The Advanced settings section of the Environment management settings form is expanded." src="./media/environment-details-advanced-settings.png" width=600>

The **Enable operational responsibility** selection determines how alerts and support inquiries are routed. When operational responsibility is enabled, the contact team assigned to each installed Product receives alert notifications. When operational responsibility is disabled, notifications are instead delegated to the contact team for the Environment.

You can edit roles for the Environment in the **Roles** tab.

<img alt="The Roles tab of the Environment management settings form." src="./media/environment-details-roles.png" width=600>

Learn more about the [possible roles for Environments](/docs/apollo/core/authorization/#roles-for-environments-and-entities).

Select **Update** when you are finished editing. This will create a change request to update the Environment management settings.
