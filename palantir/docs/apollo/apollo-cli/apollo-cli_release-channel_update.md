---
title: "Documentation | Apollo CLI > apollo-cli release-channel update [Experimental]"
source_url: "https://www.palantir.com/docs/apollo/apollo-cli/apollo-cli_release-channel_update/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
<!-- This file is auto-generated in the apollo-cli repo by ./godelw generate. Do not update manually! -->

# apollo-cli release-channel update \[Experimental]

:::callout{theme="neutral"}
This command is [Experimental](/docs/apollo/apollo-references/developer-api-limited-support-policies/). To [enable this command](/docs/apollo/apollo-getting-started/apollo-cli-getting-started/#configure-experimental-and-deprecated-commands), run the `apollo-cli configure` command and enable `V2 experimental commands`.
:::

Update a release channel's metadata

Updates a release channel's metadata including description, label requirements, and archive status.

The command fetches the current channel state to obtain the revision number for optimistic concurrency control.

Example:

# Update description

apollo-cli release-channel update MY\_CHANNEL --description "New description"

# Set label requirements that must exist (replaces existing)

apollo-cli release-channel update MY\_CHANNEL \
\--label-requirement "label1" \
\--label-requirement "label2"

# Set label requirements with specific values

apollo-cli release-channel update MY\_CHANNEL \
\--label-requirement-value "approval.palantir.build/approved=true"

# Clear all label requirements

apollo-cli release-channel update MY\_CHANNEL --clear-label-requirements

# Archive a channel

apollo-cli release-channel update MY\_CHANNEL --archive --archive-rationale "No longer needed"

# Unarchive a channel

apollo-cli release-channel update MY\_CHANNEL --unarchive

# Use --space-id for omniscient mode

apollo-cli release-channel update MY\_CHANNEL --description "New desc" --space-id my-space-id

```bash
apollo-cli release-channel update <channel-name> [flags]
```

### Flags

| Flag                      | Use                      |
| ------------------------- | ------------------------ |
| `--archive` | Archive the release channel (makes it read-only) |
| `--archive-rationale` | Rationale for archiving (required with --archive) |
| `--clear-label-requirements` | Remove all label requirements |
| `--description` | Update the channel description |
| `--dry-run` | Print the operations that would be performed |
| `-h`, `--help` | Help for update |
| `--label-requirement` | Label ID that must exist on product releases (can be specified multiple times) |
| `--label-requirement-value` | Label ID with required value in format 'labelId=value' (can be specified multiple times) |
| `--unarchive` | Unarchive the release channel |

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

* [apollo-cli release-channel](/docs/apollo/apollo-cli/apollo-cli_release-channel/): Manage Apollo Release Channels
