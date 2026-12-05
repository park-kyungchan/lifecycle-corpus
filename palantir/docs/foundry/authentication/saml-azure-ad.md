---
title: "Documentation | SAML > Entra ID (Azure AD)"
source_url: "https://www.palantir.com/docs/foundry/authentication/saml-azure-ad/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure SAML 2.0 integration for Entra ID (Azure AD)

This section contains steps specific to Entra ID (formerly known as Azure AD) for configuring the SAML 2.0 integration as part of the broader [end-to-end authentication via SAML 2.0 tutorial](/docs/foundry/authentication/saml-getting-started/).

You can also find a [quickstart guide ↗](https://docs.microsoft.com/en-us/azure/active-directory/saas-apps/palantir-foundry-tutorial) in the Microsoft documentation.

If you received a Foundry setup link to configure your initial SAML integration, skip to the next step. Otherwise, you can add a new SAML provider:

1. Go to the **Authentication** tab in Control Panel.
2. Select **Add provider**, enter a name (for example, `My Azure AD SAML`), and select **Create**.
3. In the **SAML** section, configure the SAML integration metadata and other values.

![SAML](/docs/resources/foundry/authentication/authentication-saml-azure.png)

In the [Azure Portal ↗](https://portal.azure.com), select **Microsoft Entra ID**, then **Enterprise Applications**, and **New application**. Search for **Palantir Foundry** and then select **Create**.

![New application](/docs/resources/foundry/authentication/authentication-azure-new-application.png)

Once created, select the **Getting Started** box for **2. Set up single sign on**.

![Single sign on](/docs/resources/foundry/authentication/authentication-azure-new-application-sso.png)

You will then be prompted to select a single sign-on method. Choose **SAML**.

![SAML](/docs/resources/foundry/authentication/authentication-azure-new-application-saml.png)

## SAML integration metadata

In Foundry, download the **SAML integration metadata XML**, upload the XML to Azure using **Upload metadata file**, and then **Save**.

![SAML integration metadata](/docs/resources/foundry/authentication/authentication-azure-saml-integration-metadata.png)

## Attribute mapping

You can define the following mappings for user attributes in **Attribute mapping**. If using a Foundry setup link, Azure attribute mappings will be pre-filled.

:::callout{theme="warning" title="Configure a stable NameID"}
Entra ID defaults `NameID` to the user principal name (UPN), which can change. We recommend configuring `NameID` to use Object ID (`user.objectid`), which remains stable for the lifetime of the user object within its Entra tenant, or setting `NameID` to another immutable, stable identifier. <br><br>
For new integrations, edit **Unique User Identifier (Name ID)** under **Single sign-on > Attributes & Claims** in Entra ID. Set **Source** to **Attribute** and **Source attribute** to `user.objectid`, then select **Save** before users first sign in. <br><br>
For existing integrations, contact Palantir Support before changing `NameID` to avoid disrupting account access.
:::

* **ID:** `NameID`
* **Username:** `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/name`
* **Email:** `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress`
* **First name:** `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/givenname`
* **Last name:** `http://schemas.xmlsoap.org/ws/2005/05/identity/claims/surname`

![Attribute mapping](/docs/resources/foundry/authentication/authentication-azure-attribute-mapping.png)

If you would like to configure provider groups, select **Add a group claim** under **User Attributes & Claims** in the Azure Portal. In Foundry, add `http://schemas.microsoft.com/ws/2008/06/identity/claims/groups` as a **Group attribute mapping**, with no **User groups’ attribute pattern**.

## Identity provider metadata

In Azure AD, download your identity provider's metadata XML file by using the link next to **Federation Metadata XML** under **SAML Signing Certificate**, and upload it to Foundry in the **Identity provider metadata** block.

![Identity provider metadata](/docs/resources/foundry/authentication/authentication-azure-idp-metadata.png)

## Finishing and saving

In Foundry, add email domains associated with this SAML 2.0 integration under **Email domains**.

Finish by saving your SAML 2.0 integration and proceed to [multi-factor authentication](/docs/foundry/authentication/multi-factor-auth/).
