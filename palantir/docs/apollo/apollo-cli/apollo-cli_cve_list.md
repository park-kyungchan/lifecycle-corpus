---
title: "Documentation | Apollo CLI > apollo-cli cve list"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_cve_list/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli cve list

List CVE due dates per product release and container image

List CVE due dates per product release and container image.

For each CVE found in the queried releases, outputs one row per affected container
image showing the product coordinate, CVE ID, container image, and due date. CVEs
with active findings show "Overdue" for the due date.

Input sources (at least one required):

1. An environment (-e): Query all product releases from entities in the environment
2. A YAML file (-f): Query Maven coordinates listed in the provided YAML file
3. A product ID (-p): Query the latest release for the specified product

Example usage:

# List CVE due dates for all releases in an environment

apollo-cli cve list -e my-environment

# List CVE due dates for the latest release of a specific product

apollo-cli cve list -p com.palantir.foo:bar

# List CVE due dates for coordinates in a file

apollo-cli cve list -f coordinates.yaml

# Output as JSON

apollo-cli cve list -e my-environment -o json

```bash
apollo-cli cve list [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `-e`, `--environment` | Environment |
| `-h`, `--help` | Help for list |
| `-f`, `--maven-coordinates-file` | File containing a list of maven coordinates (yaml format) |
| `-p`, `--product-id` | Product ID of the form 'group:product' |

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
| `--space-id` | Space ID to use for certain space-scoped commands |
| `--sso-callback-port` | Local loopback port for the SSO OAuth callback; 0 selects an available ephemeral port |

### See also

* [apollo-cli cve](/docs/apollo/apollo-cli/apollo-cli_cve/): Check product releases for security vulnerabilities
