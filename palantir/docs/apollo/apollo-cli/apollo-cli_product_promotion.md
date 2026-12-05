---
title: "Documentation | Apollo CLI > apollo-cli product promotion [Experimental]"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product_promotion/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product promotion \[Experimental]

:::callout{theme="neutral"}
This command is [Experimental](/docs/apollo/apollo-references/developer-api-limited-support-policies/). To [enable this command](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#configure-experimental-and-deprecated-commands), run the `apollo-cli configure` command and enable `V2 experimental commands`.
:::

Manage Apollo product promotion pipelines

Manage promotion pipelines for Apollo products.

Promotion pipelines automate the process of promoting product releases through
release channels based on configurable conditions and stages.

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `-h`, `--help` | Help for promotion |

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

* [apollo-cli product](/docs/apollo/apollo-cli/apollo-cli_product/): Interact with Apollo products
* [apollo-cli product promotion append](/docs/apollo/apollo-cli/apollo-cli_product_promotion_append/): Append promotion pipeline stages from a template
* [apollo-cli product promotion disable](/docs/apollo/apollo-cli/apollo-cli_product_promotion_disable/): Disable the promotion pipeline for a product
* [apollo-cli product promotion enable](/docs/apollo/apollo-cli/apollo-cli_product_promotion_enable/): Enable the promotion pipeline for a product
* [apollo-cli product promotion get](/docs/apollo/apollo-cli/apollo-cli_product_promotion_get/): Get promotion pipeline configuration for a product
* [apollo-cli product promotion set](/docs/apollo/apollo-cli/apollo-cli_product_promotion_set/): Set or update the promotion pipeline from a configuration file
