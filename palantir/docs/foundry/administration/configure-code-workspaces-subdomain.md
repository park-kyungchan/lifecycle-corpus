---
title: "Documentation | Enrollment settings > Configure a subdomain for Code Workspaces"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-code-workspaces-subdomain/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure a subdomain for Code Workspaces

[Code Workspaces](/docs/foundry/code-workspaces/overview/) can serve workspace editors from a dedicated subdomain. Request the subdomain once for the enrollment, then configure each organization that should use it.

## Request the subdomain

Start with an [enrollment domain](/docs/foundry/administration/configure-domains-and-certificates/) that supports subdomain requests. If the parent domain is a custom domain, make sure that a certificate in Control Panel covers the subdomain, for example by using a wildcard certificate for the parent domain. If the parent domain's **Actions** menu does not list **Request a Code Workspace subdomain**, contact Palantir Support.

1. In Control Panel, open **Enrollment settings > Domains & certificates**. Find the parent domain, such as `company.palantirfoundry.com`.
2. Open the parent domain's **Actions** menu and select **Request a Code Workspace subdomain**. <br><br>
   ![The Actions menu highlights Request a Code Workspace subdomain.](/docs/resources/foundry/administration/code-workspaces-subdomain-request-actions.png) <br><br>
3. Review the hostname, which has the form `containers.<parent-domain>`, and select **Request**. <br><br>
   ![The Code Workspaces request dialog shows containers.company.palantirfoundry.com.](/docs/resources/foundry/administration/code-workspaces-subdomain-request.png) <br><br>

An `Enrollment Administrator` or `Information Security Officer` can approve the request in the [Control Panel Approvals inbox](/docs/foundry/administration/control-panel-approvals/#approvals-inbox). After registration, expand the parent domain in **Domains & certificates**. The subdomain appears with the **Code Workspaces** type.

If you use a custom parent domain, check that the new hostname resolves to the same Foundry environment as its parent. If needed, [create or update the DNS record for the new hostname](/docs/foundry/administration/configure-domains-and-certificates/#5-update-the-domain-name-server-dns).

## Allow the workspace origin in the content security policy

1. In Control Panel, select the organization that will use the subdomain. Open **Content Security Policy > Manual Configuration**.
2. Expand `frame-src` and `connect-src`. Foundry uses `frame-src` to embed the editor and `connect-src` to connect to the workspace origin.
3. For each directive without a matching entry or wildcard, select **Add**. Enter the HTTPS origin for the hostname from [Request the subdomain](#request-the-subdomain), such as `https://containers.company.palantirfoundry.com`.
4. Save your changes.

![The connect-src entry shows the HTTPS origin for Code Workspaces.](/docs/resources/foundry/administration/code-workspaces-subdomain-connect-src.png)

<details>
<summary>View the frame-src example</summary>

![The frame-src entry shows the same Code Workspaces origin.](/docs/resources/foundry/administration/code-workspaces-subdomain-frame-src.png)

</details>

## Select the subdomain for an organization

:::callout{theme="neutral"}
For each organization that should use the subdomain, configure its content security policy and select the subdomain in **Manage domains**.
:::

1. In Control Panel, open **Organization management**. Open the organization's **Actions** menu and select **Manage domains**.
2. Under **Code Workspaces domains**, open **Select primary domain** and choose your registered hostname, such as `containers.company.palantirfoundry.com`. <br><br>
   ![The Code Workspaces domains dropdown lists containers.company.palantirfoundry.com.](/docs/resources/foundry/administration/code-workspaces-subdomain-primary-domain.png) <br><br>

Control Panel saves the selection automatically. If the hostname appears in the dropdown but you cannot select it, confirm that both `frame-src` and `connect-src` allow the workspace origin. To restore the default domain, select **Default** in the same dropdown.

Allow up to 15 minutes for the selection to take effect. The selection applies to users whose primary organization is the one you configured. To verify the hostname, sign in as one of these users and open a workspace. Check the editor's hostname in the [browser's network tab](/docs/foundry/getting-help/debug-using-devtools/#network-tab).
