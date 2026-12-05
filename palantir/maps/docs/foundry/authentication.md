Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/authentication

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/authentication/group-assignment.md · Documentation | Authentication > Group assignment · copied 2026-12-05 · 61 lines
  - 15 Defining rule based groups · 17 › Rules · 29 › Groups · 45 Validation and testing · 57 Migrating to rule based groups from group AUM
- palantir/docs/foundry/authentication/host-settings.md · Documentation | Authentication > Host settings · copied 2026-12-05 · 39 lines
  - 13 View host settings · 21 Manage host settings · 27 › Update default provider · 31 › Update logo · 35 › Update login instructions
- palantir/docs/foundry/authentication/intake-forms.md · Documentation | Authentication > Intake forms · copied 2026-12-05 · 76 lines
  - 13 Intake form management · 19 › Form editor · 40 › Supplemental forms · 46 › Settings · 56 › Publishing · 60 Intake form completion · 70 Intake form review
- palantir/docs/foundry/authentication/multi-factor-auth.md · Documentation | Authentication > Multi-factor authentication · copied 2026-12-05 · 34 lines
- palantir/docs/foundry/authentication/oidc-getting-started.md · Documentation | OIDC > Getting started · copied 2026-12-05 · 131 lines
  - 17 Network egress · 21 OIDC concepts · 25 › Redirect URL · 29 › Logout URL · 33 › OIDC integration metadata · 46 › Client credentials · 52 › Authentication method · 59 › Scopes · 65 › Email domain matching · 77 › Supported hosts · 83 › Attribute mapping · 112 › Advanced settings
- palantir/docs/foundry/authentication/org-assignment.md · Documentation | Authentication > Organization assignment · copied 2026-12-05 · 63 lines
  - 13 Default Organization or advanced rules · 25 › Define Organization assignment rules · 33 › User rules · 43 › Group rules · 53 No organization
- palantir/docs/foundry/authentication/overview.md · Documentation | Authentication > Overview · copied 2026-12-05 · 13 lines
- palantir/docs/foundry/authentication/saml-azure-ad.md · Documentation | SAML > Entra ID (Azure AD) · copied 2026-12-05 · 71 lines
  - 35 SAML integration metadata · 41 Attribute mapping · 61 Identity provider metadata · 67 Finishing and saving
- palantir/docs/foundry/authentication/saml-getting-started.md · Documentation | SAML > Getting started · copied 2026-12-05 · 139 lines
  - 13 Concepts · 17 › SAML integration metadata · 28 › Identity provider metadata · 39 › Email domain matching · 51 › Supported hosts · 60 › Map attributes · 94 › Advanced settings · 104 Configure SAML 2.0 integration · 112 Troubleshooting · 114 › “Login failed as a suitable authentication provider could not be located. Please contact your administrator for further assistance.” error
  - 118 › "There are x providers with certificates expiring within 30 days."
- palantir/docs/foundry/authentication/saml-okta.md · Documentation | SAML > Okta · copied 2026-12-05 · 68 lines
  - 23 SAML integration metadata · 34 Attribute mapping · 58 Identity provider metadata · 64 Finish and save
- palantir/docs/foundry/authentication/saml-other-idp.md · Documentation | SAML > Other identity providers · copied 2026-12-05 · 35 lines
- palantir/docs/foundry/authentication/saml-provider-update.md · Documentation | SAML > SAML provider updates in Control Panel · copied 2026-12-05 · 49 lines
  - 19 In-place SAML provider update · 37 External-to-external SAML provider update
- palantir/docs/foundry/authentication/scim-common-issues.md · Documentation | SCIM provisioning > Common questions and issues · copied 2026-12-05 · 43 lines
- palantir/docs/foundry/authentication/scim-enable.md · Documentation | SCIM provisioning > Enabling SCIM on a Foundry authentication provider · copied 2026-12-05 · 64 lines
  - 15 1. Determine if you need a SCIM subdomain · 21 2. Enable SCIM on the authentication provider · 37 3. Configure network ingress · 50 4. Generate SCIM credentials
- palantir/docs/foundry/authentication/scim-entra-id.md · Documentation | SCIM provisioning > Provisioning with Microsoft Entra ID (formerly Azure AD, Azure Active Directory) · copied 2026-12-05 · 75 lines
  - 19 Configuration steps · 21 › SAML · 73 › OIDC
- palantir/docs/foundry/authentication/scim-other-idp.md · Documentation | SCIM provisioning > Using other identity providers · copied 2026-12-05 · 15 lines
- palantir/docs/foundry/authentication/scim-overview.md · Documentation | SCIM provisioning > Overview · copied 2026-12-05 · 17 lines
- palantir/docs/foundry/authentication/test-provider-integration.md · Documentation | Authentication > Enable and test identity provider integration · copied 2026-12-05 · 36 lines
  - 11 Enable authentication · 17 Test integration
- palantir/docs/foundry/authentication/user-directory-passkey-government.md · Documentation | Self-service user directory > Configure hardware passkeys for FIPS and AAL3 · copied 2026-12-05 · 92 lines
  - 15 Verify the authenticator configuration · 29 › YubiKey 5 FIPS Series configuration example · 37 Prepare administrator access · 56 Register and verify a hardware passkey · 67 Confirm deployment controls · 73 Replace a lost or rejected authenticator · 81 Request a FedRAMP exception
- palantir/docs/foundry/authentication/user-directory-passkey-profiles.md · Documentation | Self-service user directory > Configure passkey profiles · copied 2026-12-05 · 92 lines
  - 17 Choose a passkey profile · 41 Change your directory policy · 64 › Configure a Custom profile · 72 Understand attestation and existing credentials · 82 Troubleshoot policy changes
- palantir/docs/foundry/authentication/user-directory.md · Documentation | Self-service user directory > Manage users within your enrollment · copied 2026-12-05 · 142 lines
  - 17 Access user management · 25 Add a new user · 39 Manage passkeys · 57 › Delete passkeys · 70 › Add a passkey · 82 › Passkey name visibility · 86 Disable user access · 102 Re-enable user access · 118 Delete a user · 138 Grant user permission to manage users of the enrollment
