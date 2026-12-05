---
title: "Documentation | Organization settings > Configure user and group visibility"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-user-and-group-visibility/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure user and group visibility

**Member discovery** settings in Control Panel allow administrators to control whether users within an organization can discover other users and groups in the same organization. This feature provides enhanced privacy and security isolation by preventing users from seeing other members of their organization.

By default, users in an organization can discover other users and groups within the same organization. Disabling **Discover users** or **Discover groups** prevents this visibility while maintaining normal functionality for administrators and application operations.

The **Manage users in the organization** and **Create and manage groups in the organization** workflows grant user and group discovery, respectively. The **Organization administrator** and **Users and groups administrator** [Control Panel roles](/docs/foundry/administration/enrollments-and-organizations-permissions/#roles) include both workflows by default. These discovery permissions still apply when member discovery is disabled. Manage these roles in [**Control Panel > Organization permissions**](/docs/foundry/administration/enrollments-and-organizations-permissions/#levels-of-permissions).

Guest members of an organization can also be assigned Control Panel roles that include these workflows, allowing them to discover users or groups in that organization. For more information on guest members, refer to [enrollments and organization access](/docs/foundry/administration/enrollments-and-organizations-access/#guest-access-to-organizations).

Member discovery settings only affect discovery within your organization. To manage cross-organization collaboration, refer to [cross-organization collaboration](/docs/foundry/security/cross-organization-collaboration/).

For details on how group discovery and membership permissions interact, refer to [group visibility and permissions](/docs/foundry/platform-security-management/manage-groups/#group-visibility-and-permissions).

## Configure member discovery settings

Follow the guide below to configure member discovery settings for an organization:

1. Navigate to **Control Panel > Organization management**.
2. Find your organization and select **Actions > Manage member discovery**. <br><br> <img src="./media/manage-member-discovery-action.png" alt="The organization management actions menu." width="300" /> <br><br>
3. Configure member discovery settings:
   * **Discover users:** Toggle off to prevent users in this organization from discovering other users in the same organization. Users with a role that includes the **Manage users in the organization** workflow can still discover users.
   * **Discover groups:** Toggle off to prevent users in this organization from discovering groups in the same organization. Users with a role that includes the **Create and manage groups in the organization** workflow can still discover groups. <br><br>
      <img src="./media/manage-member-discovery-extension.png" alt="Member discovery settings page" width="600" />
    <br>
4. Select **Save** to apply changes.

## Consumer mode benefits

Configuring private organizations provides significant benefits when operating in consumer mode.

### User privacy

Consumers cannot see other consumer users, maintaining privacy between different customer accounts. This ensures that users from different organizations or customer bases cannot discover each other's existence.

### Group isolation

Prevents discovery of internal administrative groups and other consumer-specific groups. Users will not be able to browse or discover groups that are not visible to them.

### Security enhancement

Reduces information disclosure about organization structure and membership. This limits attack surface by preventing users from gathering intelligence about the organization's structure.

### Expected behavior

Administrators can see all users as expected, ensuring that administrative functions continue to work normally while consumer users have restricted visibility.

## Impact on functionality

:::callout{theme="warning"}
Member discovery settings do not affect existing permissions or access rights. When user or group visibility is disabled, any logic that depends on a user's ability to access user or group details may fail. Restricted views will continue to work, but any user-defined logic that relies on user or group visibility will not be able to access that information.
:::

When member discovery is disabled, features will be impacted as follows:

* **Users cannot:** Browse or search for other users and groups within their organization.
* **Users can:** Collaborate with users and groups from other organizations based on cross-organization visibility settings.
* **Administrators retain:** Full visibility and management capabilities across all users and groups.
* **Applications can:** Function normally with existing permissions and access patterns.
