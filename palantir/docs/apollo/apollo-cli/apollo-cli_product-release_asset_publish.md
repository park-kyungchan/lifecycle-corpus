---
title: "Documentation | Apollo CLI > apollo-cli product-release asset publish"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product-release_asset_publish/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product-release asset publish

Creates and publishes an asset product TGZ to Apollo.

Creates an asset product TGZ with the provided Maven coordinate. The asset subdirectory contents are taken from the specified local directory. The command then publishes both the asset TGZ and its product release to Apollo using the specified publisher parameters. If you want to publish a product to an enrollment you are not a member of the primary org for, then set the spaceID for the enrollment using the global '--space-id' flag.

```bash
apollo-cli product-release asset publish [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--asset-path` | File or directory to include in the published asset |
| `-h`, `--help` | Help for publish |
| `--images` | Container image URIs that enable Apollo to know which images it needs to check for availability before recommending an upgrade to a containerized entity. |
| `--label-name` | Name of the label added to the product release |
| `--label-value` | Value of the label added to the product release |
| `--manifest-extension` | Extension of the manifest file |
| `--manifest-extension-key` | Key of the manifest extension |
| `--manifest-extension-value` | Value of the manifest extension |
| `--manifest-file` | Manifest file |
| `--maven-coordinate` | Maven coordinate for the artifact |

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

* [apollo-cli product-release asset](/docs/apollo/apollo-cli/apollo-cli_product-release_asset/): Commands for working with assets
