---
title: "Documentation | Enrollment settings > Configure a subdomain for the Docker registry"
source_url: "https://www.palantir.com/docs/foundry/administration/configure-docker-registry-subdomain/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure a subdomain for the Docker registry

Foundry can use a dedicated subdomain as the registry hostname when users publish Docker images from an [Artifact repository](/docs/foundry/code-repositories/artifact-repositories-overview/). The publishing instructions for Maven and Conda use your usual Foundry hostname. Request the subdomain once for the enrollment, then select it for each organization that should use it.

## Request the subdomain

Start with an [enrollment domain](/docs/foundry/administration/configure-domains-and-certificates/) that supports subdomain requests. If the parent domain is a custom domain, make sure that a certificate in Control Panel covers the subdomain, for example by using a wildcard certificate for the parent domain. If the parent domain's **Actions** menu does not list **Request a Docker Registry subdomain**, contact Palantir Support.

1. In Control Panel, open **Enrollment settings > Domains & certificates**. Find the parent domain, such as `company.palantirfoundry.com`.
2. Open the parent domain's **Actions** menu and select **Request a Docker Registry subdomain**. <br><br>
   ![The Actions menu highlights Request a Docker Registry subdomain.](/docs/resources/foundry/administration/subdomain-request-actions.png) <br><br>
3. Review the hostname, which has the form `container-registry.<parent-domain>`, and select **Request**. <br><br>
   ![The Docker Container Registry request dialog shows container-registry.company.palantirfoundry.com.](/docs/resources/foundry/administration/docker-registry-subdomain-request.png) <br><br>

An `Enrollment Administrator` or `Information Security Officer` can approve the request in the [Control Panel Approvals inbox](/docs/foundry/administration/control-panel-approvals/#approvals-inbox). After registration, expand the parent domain in **Domains & certificates**. The subdomain appears with the **Docker Registry** type.

If you use a custom parent domain, check that the new hostname resolves to the same Foundry environment as its parent. If needed, [create or update the DNS record for the new hostname](/docs/foundry/administration/configure-domains-and-certificates/#5-update-the-domain-name-server-dns).

## Select the subdomain for an organization

:::callout{theme="neutral"}
Select the subdomain in **Manage domains** for each organization that should use it.
:::

1. In Control Panel, open **Organization management**. Open the organization's **Actions** menu and select **Manage domains**.
2. Under **Docker Container Registry domains**, open **Select primary domain** and choose your registered hostname, such as `container-registry.company.palantirfoundry.com`. <br><br>
   ![The Docker Container Registry domains dropdown lists container-registry.company.palantirfoundry.com.](/docs/resources/foundry/administration/docker-registry-subdomain-primary-domain.png) <br><br>

Control Panel saves the selection automatically. To restore the default domain, select **Default** in the same dropdown.

Allow up to 15 minutes for the selection to take effect. The selection applies to users whose primary organization is the one you configured. To verify the hostname, sign in as one of these users and open an Artifact repository. On the **Publish** tab, select **Docker** and check the registry hostname in the [publishing instructions](/docs/foundry/code-repositories/publish-artifact/).
