---
title: "Documentation | Apollo CLI > apollo-cli module"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_module/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli module

Manage Apollo modules

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `-h`, `--help` | Help for module |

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
* [apollo-cli module create](/docs/apollo/apollo-cli/apollo-cli_module_create/): Creates a new module
* [apollo-cli module diff](/docs/apollo/apollo-cli/apollo-cli_module_diff/): Diff two module definitions
* [apollo-cli module evaluate](/docs/apollo/apollo-cli/apollo-cli_module_evaluate/): Evaluates a module definition to predict how it could behave when installed
* [apollo-cli module flatten](/docs/apollo/apollo-cli/apollo-cli_module_flatten/): Flatten a composite module definition
* [apollo-cli module get](/docs/apollo/apollo-cli/apollo-cli_module_get/): Get a single Apollo module by product ID
* [apollo-cli module install](/docs/apollo/apollo-cli/apollo-cli_module_install/): Install a module into an Apollo environment
* [apollo-cli module list](/docs/apollo/apollo-cli/apollo-cli_module_list/): List Apollo modules
* [apollo-cli module lock](/docs/apollo/apollo-cli/apollo-cli_module_lock/): Generate lock file(s) for one or more module definitions
* [apollo-cli module update](/docs/apollo/apollo-cli/apollo-cli_module_update/): Updates the revisions of every submodule to latest
