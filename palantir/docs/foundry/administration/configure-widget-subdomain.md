---
title: "Documentation | Enrollment settings > Configure a subdomain for custom widgets"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-widget-subdomain/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure a subdomain for custom widgets

Workshop can load your organization's [custom widgets](/docs/foundry/custom-widgets/overview/) from a dedicated subdomain. Request the subdomain once for the enrollment, then configure each organization that should use it.

## Request the subdomain

Start with an [enrollment domain](/docs/foundry/administration/configure-domains-and-certificates/) that supports subdomain requests. If the parent domain is a custom domain, make sure that a certificate in Control Panel covers the subdomain, for example by using a wildcard certificate for the parent domain. If the parent domain's **Actions** menu does not list **Request a Widgets subdomain**, contact Palantir Support.

1. In Control Panel, open **Enrollment settings > Domains & certificates**. Find the parent domain, such as `company.palantirfoundry.com`.
2. Open the parent domain's **Actions** menu and select **Request a Widgets subdomain**. <br><br>
   ![The Actions menu highlights Request a Widgets subdomain.](/docs/resources/foundry/administration/widget-subdomain-request-actions.png) <br><br>
3. Review the hostname, which has the form `sandboxes.<parent-domain>`, and select **Request**. <br><br>
   ![The Widgets request dialog shows sandboxes.company.palantirfoundry.com.](/docs/resources/foundry/administration/widget-subdomain-request.png) <br><br>

An `Enrollment Administrator` or `Information Security Officer` can approve the request in the [Control Panel Approvals inbox](/docs/foundry/administration/control-panel-approvals/#approvals-inbox). After registration, expand the parent domain in **Domains & certificates**. The subdomain appears with the **Widgets** type.

If you use a custom parent domain, check that the new hostname resolves to the same Foundry environment as its parent. If needed, [create or update the DNS record for the new hostname](/docs/foundry/administration/configure-domains-and-certificates/#5-update-the-domain-name-server-dns).

## Allow the Widgets origin in the content security policy

1. In Control Panel, select the organization that will use the subdomain. Open **Content Security Policy > Manual Configuration**.
2. Expand `frame-src`. This directive controls which origins Workshop can embed.
3. If no existing entry or wildcard covers the Widgets origin, select **Add**. Enter the HTTPS origin for the hostname from [Request the subdomain](#request-the-subdomain), such as `https://sandboxes.company.palantirfoundry.com`, and save your changes.

![The frame-src entry shows the HTTPS origin for custom widgets.](/docs/resources/foundry/administration/widget-subdomain-frame-src.png)

## Select the subdomain for an organization

:::callout{theme="neutral"}
For each organization that should use the subdomain, configure its content security policy and select the subdomain in **Manage domains**.
:::

1. In Control Panel, open **Organization management**. Open the organization's **Actions** menu and select **Manage domains**.
2. Under **Widgets domains**, open **Select primary domain** and choose your registered hostname, such as `sandboxes.company.palantirfoundry.com`. <br><br>
   ![The Widgets domains dropdown lists sandboxes.company.palantirfoundry.com.](/docs/resources/foundry/administration/widget-subdomain-primary-domain.png) <br><br>

Control Panel saves the selection automatically. If the hostname appears in the dropdown but you cannot select it, confirm that `frame-src` allows the Widgets origin. To restore the default domain, select **Default** in the same dropdown.

Allow up to 15 minutes for the selection to take effect. The selection applies to users whose primary organization is the one you configured. To verify the hostname, sign in as one of these users and open a Workshop module that uses a custom widget. Check the widget's hostname in the [browser's network tab](/docs/foundry/getting-help/debug-using-devtools/#network-tab).
