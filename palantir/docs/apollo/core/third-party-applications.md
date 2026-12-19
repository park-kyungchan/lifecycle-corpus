---
title: "Documentation | Security > Third-party applications"
source_url: "https://www.palantir.com/docs/apollo/core/third-party-applications/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Third-party applications

Use a third-party application to authenticate automated workflows in Apollo, such as publishing Product Releases from CI. Register and manage the application in **Apollo Control Panel**, available under **Applications** in the Apollo Hub sidebar. In Apollo, assign roles directly to the application to give it access to the resources it needs.

## Register a third-party application

Choose a client type based on whether the application can securely store a client secret. A **Confidential client**, such as a server-side application, can use an authorization code grant or a client credentials grant. A **Public client**, such as a browser-based application, cannot securely store a client secret and uses an authorization code grant with Proof Key for Code Exchange (PKCE). Public clients cannot use a client credentials grant.

1. In your Apollo Hub, select **Applications** in the left sidebar, then select **Apollo Control Panel**.
2. Open **Third-party applications** and select **New application**.
3. Enter an application name and an optional description.
4. Choose a client type and authorization grant. For an automated workflow that uses a service user, select **Confidential client** and enable **Client credentials grant**. This grant creates a service user for the application.
5. Review the configuration and select **Register application**.
6. Copy the client ID. If you registered a confidential client, securely store its client secret before leaving the page. Apollo Control Panel displays the secret only once.

## Enable the application

After registration, select **Enable application use**. For an existing application, select **Actions**, then **Enablement settings**. Turn on **Enable application** and save.

## Assign Apollo roles

Open the role editor for the Apollo resource the application needs to access. Use **Add more teams or applications…** to find the application by name, choose the required roles, and save.

For example, to let an application publish Releases for a single Product, [edit that Product's roles](/docs/apollo/core/authorization/#configure-rbac-for-a-single-product) and grant the application the **Release creator** role. Use [global role assignments](/docs/apollo/core/authorization/#configure-rbac-for-a-resource) for workflows that need access across resources of the same type.

## Authenticate with the application

A confidential client using a client credentials grant uses its client ID and client secret to obtain an OAuth 2.0 access token for its service user. To use these credentials with the Apollo CLI, select the `service-user` token provider when you [configure authentication](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#authentication). For a publishing workflow, follow the [CI publishing guide](/docs/apollo/core/ci-publish-setup/).

## Manage the application

The Manage application interface is only available to permissioned members of the managing Organization for a third-party application.

In **Apollo Control Panel**, open **Third-party applications**. From the application's **Actions** menu, select **Manage application** to edit its registration.

* To rotate the client secret, select **Rotate secret** and confirm. Store the new secret securely and update each workflow that uses it. The previous secret can no longer be used to obtain access tokens.
* To disable the application, select **Enablement settings** from the application's **Actions** menu. Turn off **Enable application** and save.
* To permanently remove the registration, select **Delete application** from **Manage application** and confirm.
