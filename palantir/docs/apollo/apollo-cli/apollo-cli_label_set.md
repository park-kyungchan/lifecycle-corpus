---
title: "Documentation | Apollo CLI > apollo-cli label set [Experimental]"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_label_set/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli label set \[Experimental]

:::callout{theme="neutral"}
This command is [Experimental](/docs/apollo/apollo-references/developer-api-limited-support-policies/). To [enable this command](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#configure-experimental-and-deprecated-commands), run the `apollo-cli configure` command and enable `V2 experimental commands`.
:::

Set (or overwrite) a label on an Apollo resource

Set (or overwrite) the value of a label applied to an Apollo resource.

Arguments: <resource-type>   the kind of Apollo resource being labeled
(see "Supported resource types" below) <resource-id>     the identifier of the resource — format depends on
the resource type (also below)

The label is identified by its label ID; if a value is already applied,
it is overwritten.

Examples:
apollo-cli label set product-release com.palantir.product\:foo:1.0.0 \
\--label-id release-quality --label-value gold
apollo-cli label set environment dev-1234 \
\--label-id stage --label-value development

If you want to set a label on a resource in an enrollment you are not a
member of the primary org for, set the spaceID using the global
'--space-id' flag.

Supported resource types:
entity            identifier: Apollo Entity ID (AEID)
environment       identifier: environment ID including suffix (e.g. dev-1234)
product           identifier: product ID (e.g. com.palantir.product:foo)
product-release   identifier: maven coordinate (e.g. com.palantir.product\:foo:1.0.0)
resource          identifier: any resource RID, used as-is (e.g. ri.apollo.main.module-series.example)

```bash
apollo-cli label set <resource-type> <resource-id> [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--dry-run` | Print the operations that would be performed |
| `-h`, `--help` | Help for set |
| `--label-id` | ID of the label to set |
| `--label-value` | Value to assign to the label |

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

* [apollo-cli label](/docs/apollo/apollo-cli/apollo-cli_label/): Manage labels on Apollo resources
