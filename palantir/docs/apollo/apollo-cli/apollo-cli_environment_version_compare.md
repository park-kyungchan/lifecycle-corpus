---
title: "Documentation | Apollo CLI > apollo-cli environment version compare"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_environment_version_compare/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli environment version compare

Compare entity versions with latest available on release channels

Compare the current versions of entities in an environment with the latest
versions available on their configured release channels.

By default, only entities that have updates available are shown. Use the --all
flag to show all entities including those that are up to date.

You can override the release channel for all entities using the -r flag.

Example usage:

# Compare entity versions in an environment

apollo-cli environment version compare apollo-env-123

# Compare with a specific release channel override

apollo-cli environment version compare apollo-env-123 -r STABLE

# Show all entities, including up-to-date ones

apollo-cli environment version compare apollo-env-123 --all

```bash
apollo-cli environment version compare <environment-id> [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--all` | Show all items including those with no changes |
| `-h`, `--help` | Help for compare |
| `-r`, `--release-channel` | Release channel |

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

* [apollo-cli environment version](/docs/apollo/apollo-cli/apollo-cli_environment_version/): Manage entity versions in an environment
