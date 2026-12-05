---
title: "Documentation | SAML > Other identity providers"
source_url: "https://www.palantir.com/docs/foundry/authentication/saml-other-idp/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Configure SAML 2.0 integration for other identity providers

This section contains general steps for configuring the SAML 2.0 integration as part of the broader [end-to-end authentication via SAML 2.0 tutorial](/docs/foundry/authentication/saml-getting-started/).

If you received a Foundry setup link to configure your initial SAML integration, skip to the next step. Otherwise, you can add a new SAML provider:

1. Go to the **Authentication** tab in Control Panel.
2. Select **Add provider**, enter a name (for example, `My Azure AD SAML`), and select **Create**.
3. In the **SAML** section, configure the SAML integration metadata and other values.

![SAML](/docs/resources/foundry/authentication/authentication-saml-azure.png)

The first block in this page contains Foundry’s metadata in different forms: an XML metadata file, individual entity ID, ACS URL, and so on. Go to your identity provider and use this metadata to create a SAML integration. The specific steps to achieve this will differ depending on your identity provider.

![SAML integration metadata](/docs/resources/foundry/authentication/authentication-integration-metadata.png)

Retrieve your identity provider’s metadata in an XML file, then upload the XML file to Foundry in the **Identity provider metadata** block.

![Identity provider metadata](/docs/resources/foundry/authentication/authentication-idp-metadata.png)

Add email domains associated with this SAML 2.0 integration under **Email domains**.

Then, fill in the **Attribute mapping** block. This block determines which attributes from your identity provider will be used for the user attributes in Foundry: **Username**, **Email**, **First Name**, and so on. You can also configure Foundry to create groups based on identity provider attributes. You may need to additionally configure your provider to include group attributes in the SAML response. You can find this information from your identity provider.

If you are unsure, insert `dummy` as a temporary value to later correct when you reach the testing stage.

Finish by saving your SAML 2.0 integration and [move on to multi-factor authentication](/docs/foundry/authentication/multi-factor-auth/).
