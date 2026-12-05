---
title: "Documentation | Apollo CLI > apollo-cli product-release"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product-release/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product-release

Manage Apollo product releases

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `-h`, `--help` | Help for product-release |

### Flags inherited from parent commands

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--apollo-client-id` | Client ID to use for generating Bearer Token |
| `--apollo-client-secret` | Client secret to use for generating Bearer Token |
| `--apollo-token` | Bearer Token to use for authenticated endpoints |
| `--apollo-token-provider` | Specifies how the Bearer Token used for authenticated Apollo endpoint calls is provided. Valid values are "auto", "static", "service-user", or "sso" (default "auto"). If "auto" is specified, the mode is picked from what is configured: "static" if "apollo-token" is set, "service-user" if "apollo-client-id" and "apollo-client-secret" are both set, otherwise "sso" (interactive browser login). Errors if both a bearer token AND (client id OR client secret) are set. If "static" is specified, the token provided by "apollo-token" is used. If "service-user" is specified, "apollo-client-id" and "apollo-client-secret" are used to generate a token from Multipass. If "sso" is specified, an interactive browser-based SSO login against Multipass is used (supports hardware keys like YubiKey); the resulting token is cached per profile and refreshed silently. The login flow is triggered automatically the first time a command needs a token and no valid cached token exists. |
| `--apollo-url` | Base URL for Apollo that is used to derive the API endpoints |
| `--debug` | Enable debug level logging |
| `-e`, `--environment` | Environment ID (including suffix) to use for environment-scoped commands |
| `--http-timeout` | Timeout in minutes for all apollo requests |
| `-k`, `--insecure-skip-verify` | Skip verification of server certificate |
| `-o`, `--output` | Output format (json,yaml,pretty) |
| `--profile` | Use a specific profile from your configuration file |
| `--quiet` | Do not print log output to stderr |
| `--space-id` | Space ID to use for certain space-scoped commands |
| `--sso-callback-port` | Local loopback port for the SSO OAuth callback; 0 selects an available ephemeral port |

### See also

* [apollo-cli](/docs/apollo/apollo-cli/apollo-cli/): CLI to interact with Apollo
* [apollo-cli product-release asset](/docs/apollo/apollo-cli/apollo-cli_product-release_asset/): Commands for working with assets
* [apollo-cli product-release create](/docs/apollo/apollo-cli/apollo-cli_product-release_create/): Creates a new product release in Apollo from an Apollo product manifest file or a product TGZ
* [apollo-cli product-release get](/docs/apollo/apollo-cli/apollo-cli_product-release_get/): Get one or more product releases
* [apollo-cli product-release helm-chart](/docs/apollo/apollo-cli/apollo-cli_product-release_helm-chart/): Manage a helm-chart product-release
* [apollo-cli product-release init](/docs/apollo/apollo-cli/apollo-cli_product-release_init/): Initializes the Apollo artifacts for a new product release
* [apollo-cli product-release list](/docs/apollo/apollo-cli/apollo-cli_product-release_list/): List product releases
* [apollo-cli product-release release-channel](/docs/apollo/apollo-cli/apollo-cli_product-release_release-channel/): Manage release-channel memberships for a ProductRelease
* [apollo-cli product-release terraform](/docs/apollo/apollo-cli/apollo-cli_product-release_terraform/): Commands for working with terraform
* [apollo-cli product-release verify](/docs/apollo/apollo-cli/apollo-cli_product-release_verify/): Verifies that the specified manifest is valid
