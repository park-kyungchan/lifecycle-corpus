---
title: "Documentation | Organization settings > Configure security presets"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-security-presets/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure security presets

You can use the **Security presets & scoped sessions** extension to configure security presets for your [organization](/docs/foundry/security/orgs-and-spaces/#organizations) in [Control Panel](/docs/foundry/administration/control-panel/), granting users quick access to commonly used security settings when they start a scoped session or apply security settings to a Foundry resource or Gotham artifact. Each preset consists of a name and optional description and can apply both [mandatory markings](/docs/foundry/security/markings/) and [Classification-based Access Controls (CBAC)](/docs/foundry/security/classification-based-access-controls/) markings. The extension organizes presets into three sections: **Sessions**, **Resources**, and **Artifacts**.

:::callout{theme="neutral"}
CBAC markings are not enabled by default on Foundry. Review the [CBAC documentation](/docs/foundry/security/classification-based-access-controls/) to learn more about the availability and use of CBAC markings.
:::

![The security preset extension in Control Panel is displayed.](/docs/resources/foundry/administration/security-presets-extension-resources.png)

To configure access presets in the **Security presets & scoped sessions** extension, you must be able to execute the **Manage Auth Chooser Enterprise Presets** workflow as part of either the `Data governance officer` or `Organization administrator` role in Control Panel's **Organization permissions** extension. If you do not have access to a role with that workflow, you must ask your organization administrator to grant you access.

![The Organization permissions extension in Control Panel displays members who can manage auth chooser enterprise presets to configure access presets.](/docs/resources/foundry/administration/access_presets_permissions.png)

## Create a session preset

To create a session preset, select the **Sessions** tab, then select **New session preset**. Provide the preset with a **Name** and optionally enter a description before you add the **Markings** that the preset applies. Select **Create session preset**.

For more information about configuring and enabling scoped sessions, review [Configure scoped sessions](/docs/foundry/administration/configure-scoped-sessions/).

## Create a file access preset

Files consist of Foundry resources and Gotham artifacts. The **Resources** and **Artifacts** tabs allow configuration for each. The process of creating and applying each file preset is similar. To create an artifact preset, select the **Artifacts** tab, then select **New artifact preset**. Provide the preset with a **Name** and optionally enter a **Description**. Select the **Organizations** where the preset is available, then add the **Markings** that the preset applies. You can also use an existing preset as a template. Select **Create artifact preset**.

:::callout{theme="neutral"}
To configure artifact presets, your enrollment must use Gotham. If you cannot configure artifact presets in Control Panel, contact Palantir Support.
:::

![The New artifact preset dialog displays fields for a name, description, template preset, and markings.](/docs/resources/foundry/administration/new-artifact-preset-dialog.png)

If your environment uses CBAC, the form also lets you add CBAC markings to your file preset.

### Set a default preset selection ordering

Select **Resource preset settings** or **Artifact preset settings** to configure the default selected preset ordering for users. The first preset that is visible to a user is selected for them by default, but they can change the preset. Presets not visible to users due to a lack of relevant marking permissions are ignored in the ordering.

![The Default selected artifact access preset popup window is displayed.](/docs/resources/foundry/administration/artifact_presets_default_selection_order.png)

## File preset visibility

All users in your organization can view the file preset if they have the `Apply marking` permission on all the markings configured as part of the preset.

Guest members of your organization cannot view or apply presets configured for your organization. They can view presets configured for their primary organization.

## Apply a file preset

After you configure and save a file preset, users in your organization can select it when setting the security of supported resources or artifacts. These include [envelope-secured Notepad documents](/docs/foundry/notepad/envelope-security/) in Foundry and Gaia maps in Gotham.

![A user applies an access preset when creating a Gaia map in Gotham.](/docs/resources/foundry/administration/access_presets_apply.png)

### Configure file security without a preset

If no presets are configured for your organization, then the file creation dialog only displays **Custom security**. Select **Edit** to configure your file's **Classification Markings** and **Other Markings** before choosing **Keep changes** > **Set security & return**.

![A Create new map modal with no access presets is displayed.](/docs/resources/foundry/administration/configure-file-security-no-preset.png)
