---
title: "Documentation | Solution setup guides > Client credentials applications"
source_url: "https://www.palantir.com/docs/foundry/consumer-mode/client-credentials-setup/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Client credentials applications

Client credentials applications are externally hosted OAuth or OSDK applications that use client credentials for authentication. These applications are ideal for pro-code solutions that require maximum user scale and allow customer-defined authentication and authorization logic outside of Foundry.

Client credentials applications are ideal for the following use cases:

* Server-to-server integrations that do not require user login.
* Automated systems that need to access Foundry data programmatically.
* Backend services that process data or trigger workflows.
* API integrations with external platforms.
* Public-facing applications that need to serve many users without individual authentication.

## Architecture

Client credentials applications authenticate using a client ID and client secret. They then receive an access token tied to a service user and use that token to make API calls to Foundry through the service user's permissions.

```
External application → OAuth Client Credentials → Service user → Foundry APIs
```

## Prerequisites

Before setting up a client credentials application, ensure that you have the following:

* Third-party application management permissions on your organization in Control Panel.
* An external hosting environment for your application.

## Setup

### Step 1: Set up a Developer Console application for client credentials

OAuth clients are now created as Developer Console applications. Follow [Create a new Developer Console application](/docs/foundry/developer-console/create-application/) to work through the creation wizard, then apply the following choices for a client credentials setup:

1. On the **Application type** page, choose **Backend service**.
2. On the **Permissions** page, choose **Application permissions**. This selection is what makes the application use the `Client credentials grant` workflow and generates its service user.
3. Note the client ID, and copy the client secret when the application is created. This is the only time the secret is visible.
4. After the application is created, set it to **Unrestricted** on the **OAuth & restrictions** page if it needs access beyond a predefined set of projects and operations. This setting is not available during creation; see [Configure application restrictions](/docs/foundry/developer-console/application-restrictions/#configure-application-restrictions).

### Step 2: Understand service user implications

For client credentials applications, Foundry creates a **service user** that acts on behalf of your application. This offers the following benefits:

* **No user login required:** Since your application displays information that is not scoped to individual users, the service user handles all operations.
* **Service user permissions:** By default, the service account does not have access to any resources. A Foundry administrator must assign the desired roles and permissions to the service user account for the client to perform actions in Foundry.
* **Authorization responsibility:** You must implement authorization logic in your application since users cannot log in individually. Your application receives a single token for all operations.
* **Permission management:** Grant the service user access to specific projects, object types, and datasets required by your application.

### Step 3: Configure service user permissions

After creating the application, configure the following permissions for the service user:

* **Project access:** Grant the service user access to projects containing required resources.
* **Ontology type access:** Grant access to the necessary ontology types. Ensure that the service user can submit actions.
* **Dataset access:** Grant access to required datasets.
* **Role assignments:** Assign appropriate roles that provide necessary API operations.

### Step 4: OSDK application implementation

For TypeScript applications, use the OSDK to generate a custom SDK library for your application. Refer to the [bootstrapping server-side TypeScript applications](/docs/foundry/developer-console/how-to-bootstrapping-server-side-typescript/) guide for more information.

The OSDK bootstrapping process consists of the following steps:

1. **Create an OSDK package:** Use Developer Console to generate an OSDK package.
2. **Add Ontology resources to the SDK:** Add the entities that your application needs to access to the OSDK resources.
3. **Install the OSDK:** Install the generated OSDK package in your application.
4. **Configure authentication:** Use the OSDK authentication client with your OAuth client credentials to access Foundry.
5. **Query data:** Query ontology data with the service user's permissions using the OSDK client.

The OSDK client provides type safety, automatic serialization, and simplified API interactions compared to raw REST API calls.

### Step 5: Verify application access

1. **Verify authentication:** Ensure that your application can successfully obtain access tokens.
2. **Test API calls:** Confirm that your application can access the required Foundry resources.

:::callout{theme="warning"}
When using a client credentials grant, remember to keep the OAuth2 client secret secure. Never store secrets in public code repositories, or within publicly accessible code in an application. <br><br>
If a secret is exposed, rotate the secret immediately.
:::

## Troubleshooting

### Authentication issues

* **Invalid client credentials:** Verify that the client ID and secret are correct. Regenerate if necessary to confirm the secret is correct.
* **Scope errors:** Ensure requested scopes are granted to the OSDK client application.
* **Network connectivity:** Check firewall and network policies to ensure your requests are making it to Foundry.

### Permission errors

* **403 Forbidden:** Review application permissions in Developer Console. A 403 error means a user does not have permission to see the application.
* **Resource not found:** If the user does not have access to resources that you expect them to see, verify that the application service user has access to those resources and they have been added to the application's ontology resources.

You now have a working client credentials application with the power of the Ontology at your fingertips. Your external application can securely access Foundry data and functionality through the service user's permissions, enabling you to build scalable consumer-facing applications with robust backend integration.
