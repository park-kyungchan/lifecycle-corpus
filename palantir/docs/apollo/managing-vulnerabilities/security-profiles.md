---
title: "Documentation | Managing Vulnerabilities > Security profiles"
source_url: "https://www.palantir.com/docs/apollo/managing-vulnerabilities/security-profiles/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Security profiles

Security profiles let you customize security-related settings, such as vulnerability service-level agreements (SLAs), for an Apollo Environment. Vulnerability SLAs define grace periods for addressing vulnerabilities of different severities. You can customize these grace periods to match the remediation requirements of each Environment.

You can create and update profiles for individual Environments or use templates to make profiles available across an organization.

## Prerequisites

Before you can change an Environment's security profile, its **Vulnerability Checks for Plans and Commands** setting must use an option other than **Use legacy settings**.

You can configure this setting at either of the following levels:

* **Space:** In **Hub settings**, select **Advanced settings** to configure the Space setting.
* **Environment:** In **Environment settings**, select **Settings Overrides** to override the Space setting for an individual Environment.

## Configure security profiles

The **Security Profiles** tab in **Hub settings** and **Environment settings** lets you create and apply security profiles with custom vulnerability grace periods.

To configure a profile for an individual Environment:

1. Open **Hub Settings**, then select **Security Profiles**.
2. Select **Create security policy** and configure the grace period for each vulnerability severity.

![The Security Profiles tab lists profiles and shows vulnerability grace periods by severity.](/docs/resources/apollo/managing-vulnerabilities/security-profiles-settings.png)

To apply a security profile to an Environment, navigate to the **Security Profile** tab of the Environment's **Settings**. Select **Change security profile**, then choose a security profile from the dropdown.

![The Security Profiles tab lets you assign a profile to your Environment.](/docs/resources/apollo/managing-vulnerabilities/assign-security-profile.png)

## Share security profiles through templates

Use the Templates application to add security profiles to a template and make them available across an organization. These template-managed profiles allow you to reuse vulnerability SLA settings across Environments.

![The Security profiles section of a template shows profiles and their vulnerability grace periods.](/docs/resources/apollo/managing-vulnerabilities/security-profiles-template.png)

## Configure security profiles for Mission Manager Environments

You can configure a security profile for a Mission Manager Environment through Mission Manager toolbox or Fleet Management.

### Mission Manager toolbox

In the Mission Manager toolbox, select a security profile to apply to the vendor Environments managed by your Mission Manager Environment.

Configuring a profile opens a [change request](/docs/apollo/managing-changes/change-requests/) to apply the security profile to each vendor Environment. Apollo blocks any profile that is not accessible to an existing vendor Environment. Before applying a profile, ensure that every existing vendor Environment can access it.

### Fleet Management

In Fleet Management, select a Mission Manager Environment, open the actions menu, and select **Configure security profile**.

![The Mission Manager Environment drawer in Fleet Management shows Configure security profile in the actions menu.](/docs/resources/apollo/managing-vulnerabilities/security-profiles-fleet-management.png)
