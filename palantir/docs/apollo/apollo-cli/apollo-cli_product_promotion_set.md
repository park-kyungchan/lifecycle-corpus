---
title: "Documentation | Apollo CLI > apollo-cli product promotion set [Experimental]"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product_promotion_set/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product promotion set \[Experimental]

:::callout{theme="neutral"}
This command is [Experimental](/docs/apollo/apollo-references/developer-api-limited-support-policies/). To [enable this command](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#configure-experimental-and-deprecated-commands), run the `apollo-cli configure` command and enable `V2 experimental commands`.
:::

Set or update the promotion pipeline from a configuration file

Set or update the promotion pipeline configuration for a product from a YAML file.

The configuration file defines the promotion pipeline stages, including:

* Source and target release channels for each stage
* Stage type (zeroCanary or dynamic)
* Promotion conditions and thresholds

MODES:
Single product:  apollo-cli product promotion set <product-id> --file pipeline.yaml
Bulk (environment): apollo-cli product promotion set --environment <env-id> --file pipeline.yaml

Example configuration file (promotion-pipeline.yaml):
stages:
\- sourceReleaseChannel: BETA
targetReleaseChannel: RELEASE
type: zeroCanary
zeroCanary:
soakTimeInMinutes: 1440
productLabelConditions:
\- labelId: "security.palantir.build/approved"
possibleLabelValues: \["true"]
\- sourceReleaseChannel: CANARY
targetReleaseChannel: BETA
type: dynamic
dynamicConfig:
entityFilters:
\- type: environmentLabel
labelId: "env.palantir.build/tier"
possibleLabelValues: \["production"]
promotionConditions:
\- type: minHealthy
soakTimeInMinutes: 60
minHealthyThreshold:
percentage: 95.0

Example:

# Set promotion pipeline from config file (uses configured default space-id)

apollo-cli product promotion set com.example:my-product --file promotion-pipeline.yaml

# Preview changes without applying (dry run)

apollo-cli product promotion set com.example:my-product --file promotion-pipeline.yaml --dry-run

# Set with specific space ID

apollo-cli product promotion set com.example:my-product --file promotion-pipeline.yaml --space-id my-space

# Set pipeline for all products in an environment

apollo-cli product promotion set --environment my-env-id --file promotion-pipeline.yaml

# Set for all products without confirmation prompt

apollo-cli product promotion set --environment my-env-id --file promotion-pipeline.yaml --override

```bash
apollo-cli product promotion set [product-id] [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--dry-run` | Print the operations that would be performed |
| `-e`, `--environment` | Environment |
| `-f`, `--file` | A single input file |
| `-h`, `--help` | Help for set |
| `--override` | Override conflicts without prompting |
| `--space-id` | Space ID |

### Flags inherited from parent commands

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--apollo-client-id` | Client ID to use for generating Bearer Token |
| `--apollo-client-secret` | Client secret to use for generating Bearer Token |
| `--apollo-token` | Bearer Token to use for authenticated endpoints |
| `--apollo-token-provider` | Specifies how the Bearer Token used for authenticated Apollo endpoint calls is provided. Valid values are "auto", "static", "service-user", or "sso" (default "auto"). If "auto" is specified, the mode is picked from what is configured: "static" if "apollo-token" is set, "service-user" if "apollo-client-id" and "apollo-client-secret" are both set, otherwise "sso" (interactive browser login). Errors if both a bearer token AND (client id OR client secret) are set. If "static" is specified, the token provided by "apollo-token" is used. If "service-user" is specified, "apollo-client-id" and "apollo-client-secret" are used to generate a token from Multipass. If "sso" is specified, an interactive browser-based SSO login against Multipass is used (supports hardware keys like YubiKey); the resulting token is cached per profile and refreshed silently. The login flow is triggered automatically the first time a command needs a token and no valid cached token exists. |
| `--apollo-url` | Base URL for Apollo that is used to derive the API endpoints |
| `--debug` | Enable debug level logging |
| `--http-timeout` | Timeout in minutes for all apollo requests |
| `-k`, `--insecure-skip-verify` | Skip verification of server certificate |
| `-o`, `--output` | Output format (json,yaml,pretty) |
| `--profile` | Use a specific profile from your configuration file |
| `--quiet` | Do not print log output to stderr |
| `--sso-callback-port` | Local loopback port for the SSO OAuth callback; 0 selects an available ephemeral port |

### See also

* [apollo-cli product promotion](/docs/apollo/apollo-cli/apollo-cli_product_promotion/): Manage Apollo product promotion pipelines
