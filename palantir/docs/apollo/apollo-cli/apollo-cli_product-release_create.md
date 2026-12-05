---
title: "Documentation | Apollo CLI > apollo-cli product-release create"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product-release_create/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product-release create

Creates a new product release in Apollo from an Apollo product manifest file or a product TGZ

Creates a new product release in Apollo from an Apollo product manifest file or a product TGZ. Publishes only metadata and not the actual artifacts themselves. If you want to create a product release in an enrollment you are not a member of the primary org for, then set the spaceID for the enrollment using the global '--space-id' flag. For Helm chart releases, you can attach config files with --default-config (the chart's values.yaml) and optionally --config-schema (the chart's values.schema.json).

```bash
apollo-cli product-release create [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--config-schema` | Path to the config schema to publish with the release. For Helm charts, this is the optional values.schema.json. Requires --default-config. |
| `--default-config` | Path to the default configuration to publish with the release. For Helm charts, this is the values.yaml. |
| `-h`, `--help` | Help for create |
| `--manifest` | Path to the Apollo product manifest file |
| `--product-tgz` | Apollo product TGZ whose manifest & config files will be used |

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

* [apollo-cli product-release](/docs/apollo/apollo-cli/apollo-cli_product-release/): Manage Apollo product releases
