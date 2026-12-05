---
title: "Documentation | Apollo CLI > apollo-cli product-release helm-chart init"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_product-release_helm-chart_init/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli product-release helm-chart init

Initializes a new helm-chart product manifest from a local chart or remote chart repository

```bash
apollo-cli product-release helm-chart init [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--as-tgz` | If set, the output will be an Apollo product TGZ with the extension ".config.tgz" in the specified output directory. |
| `--ca-file` | Helm pull: verify certificates of HTTPS-enabled servers using this CA bundle |
| `--cert-file` | Helm pull: identify HTTPS client using this SSL certificate file |
| `--chart-path` | Path to either a local packaged chart or an unpacked chart directory |
| `-h`, `--help` | Help for init |
| `--image-pre-pull-config-timeout` | Sets the timeout for pre-pulling images (ex: '3m'). Minumum: 1m, Maximum: 90m |
| `--key-file` | Helm pull: identify HTTPS client using this SSL key file |
| `--maven-coordinate` | Maven coordinate for the artifact |
| `--name` | Helm chart name. If the chart resides in a remote OCI repository, this must be the full OCI URL (e.g. oci://repo/chartName) |
| `--output-dir` | Directory where artifacts are written |
| `--pass-credentials` | Helm pull: pass credentials to all domains |
| `--password` | Helm pull: chart repository password where to locate the requested chart |
| `--repository-url` | Helm repository URL where the requested chart can be located (oci scheme required) |
| `--resource-readiness-timeout` | Sets the length of time the Apollo agent will wait for all resources to become ready after applying changes to Kubernetes (e.g., '5m', '1h', '90m'). This does not affect the Helm timeout for applying changes and running hooks, only the wait for resources to become ready post-apply. Minimum: 3m, Maximum: 4h. Cannot be used with rollout-strategy 'applyChangesNoWait' |
| `--rollout-strategy` | Rollout strategy manifest extension: valid values are 'manageRollout' (default) and 'applyChangesNoWait' |
| `--username` | Helm pull: chart repository username where to locate the requested chart |
| `--values` | Helm template: Specify values in a YAML file.  Note that values are only used to render chart templates locally.  Default configs will need to be added in Apollo before installation. |
| `--version` | Helm chart version |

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

* [apollo-cli product-release helm-chart](/docs/apollo/apollo-cli/apollo-cli_product-release_helm-chart/): Manage a helm-chart product-release
