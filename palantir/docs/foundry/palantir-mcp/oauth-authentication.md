---
title: "Documentation | Palantir MCP > OAuth authentication"
source_url: "https://www.palantir.com/docs/foundry/palantir-mcp/oauth-authentication/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# OAuth authentication

By default, Palantir MCP authenticates with a [user token](/docs/foundry/platform-security-third-party/user-generated-tokens/) or, in a Foundry repository, your Foundry Git token. OAuth mode replaces the token with a browser sign-in. You approve Palantir MCP once in Foundry, and Palantir MCP stores and refreshes its own credentials. You do not need to generate, paste, or rotate a user token.

OAuth mode is opt-in. To use it, a platform administrator enables the Palantir MCP application for your organization, and you add `--auth=oauth` to the Palantir MCP server command in your MCP client configuration.

## Prerequisites

* Palantir MCP is enabled for local use, as described in [Installation](/docs/foundry/palantir-mcp/installation/#1-enable-palantir-mcp-in-control-panel).
* You use `palantir-mcp` version `0.16.0` or later. By default, `npx -y palantir-mcp` uses the latest version.
* Your Foundry enrollment provides Palantir MCP version `0.577.0` or later. With an earlier version, OAuth mode stops at startup and asks you to use token authentication.
* The Palantir MCP application is enabled for your organization, as described in the next section.
* Your computer can open a browser, and local port `49152` is free. Foundry returns the browser sign-in to Palantir MCP through `http://127.0.0.1:49152`.

## 1. Enable the Palantir MCP application in Control Panel

Palantir MCP uses a Palantir-managed [third-party application](/docs/foundry/platform-security-third-party/third-party-apps-overview/) named **Palantir MCP**. Before users in your organization can sign in with OAuth, an administrator must enable this application for the organization. To enable the application, you need the **Third-party application administrator** role for the organization.

1. Open **Control Panel**, choose your enrollment and organization, then select **Third party applications** under **Organization**.
2. Search for `Palantir MCP`.
3. Select **Actions > Enablement settings** next to the **Palantir MCP** application. <br><br>
   ![The Third party applications page in Control Panel lists the Palantir MCP application, with the Actions menu open on Enablement settings.](/docs/resources/foundry/palantir-mcp/palantir-mcp-oauth-third-party-applications.png) <br><br>
4. Turn on **Enable this application**. <br><br>
   ![The Enable Palantir MCP page shows the Enable this application toggle turned on, with resource restrictions set to Unrestricted.](/docs/resources/foundry/palantir-mcp/palantir-mcp-oauth-enablement-settings.png) <br><br>
5. Optionally, restrict the application under **Resource restrictions** and **Marking restrictions**. Palantir MCP can only access resources that both the restrictions and the signed-in user allow. Learn more about [enabling third-party applications](/docs/foundry/platform-security-third-party/enabling-3pa-access/).
6. Leave **Organization level consent** turned off so that each user reviews and approves the access that Palantir MCP requests. If you turn it on, users are not prompted to approve Palantir MCP themselves. <br><br>
   ![The Advanced enablement settings section shows the Organization level consent toggle turned off.](/docs/resources/foundry/palantir-mcp/palantir-mcp-oauth-organization-consent.png) <br><br>
7. Select **Save** to apply the settings to your organization.

## 2. Add `--auth=oauth` to your MCP client configuration

Follow the [installation instructions](/docs/foundry/palantir-mcp/installation/#2-configure-your-ide-to-use-palantir-mcp) for your MCP client, with the following changes:

* Add `--auth=oauth` to the Palantir MCP arguments.
* Remove `FOUNDRY_TOKEN`. In OAuth mode, Palantir MCP ignores the `FOUNDRY_TOKEN` environment variable and rejects the `--foundry-token` argument, so you can remove the `env` block, the `-e FOUNDRY_TOKEN` argument, and, for GitHub Copilot in VS Code, the `inputs` array.

In each example below, replace `<your-foundry-hostname>` with your Foundry hostname (for example, `mycompany.palantirfoundry.com`).

### Claude Code

```bash
export FOUNDRY_HOST="<your-foundry-hostname>"

claude mcp add palantir-mcp \
    --scope project \
    -- npx "-y" "palantir-mcp" "--foundry-api-url" "https://$FOUNDRY_HOST" "--auth=oauth"
```

### Cline, Cursor, and Windsurf

```json tab="json"
{
    "mcpServers": {
        "palantir-mcp": {
            "command": "npx",
            "args": [
                "-y",
                "palantir-mcp",
                "--foundry-api-url",
                "https://<your-foundry-hostname>",
                "--auth=oauth"
            ]
        }
    }
}
```

For Cursor, keep `"type": "stdio"`, and on Windows, keep `"command": "cmd /k npx"`, as shown in the [installation instructions](/docs/foundry/palantir-mcp/installation/#cursor).

### Continue

```yaml tab="yaml"
mcpServers:
  - name: palantir-mcp
    command: npx
    args:
      - "-y"
      - "palantir-mcp"
      - "--no-tool-search"
      - "--foundry-api-url"
      - "https://<your-foundry-hostname>"
      - "--auth=oauth"
```

### GitHub Copilot in VS Code

```json tab="json"
"mcp": {
    "servers": {
        "palantir-mcp": {
            "type": "stdio",
            "command": "npx",
            "args": [
                "-y",
                "palantir-mcp",
                "--foundry-api-url",
                "https://<your-foundry-hostname>",
                "--auth=oauth"
            ]
        }
    }
}
```

## 3. Approve Palantir MCP in your browser

The first time your MCP client starts Palantir MCP in OAuth mode, Palantir MCP opens the Foundry authorization page in your browser. Confirm that the page belongs to your Foundry hostname and requests access for the **Palantir MCP** application, then approve the request. Learn more about [authorizing third-party applications](/docs/foundry/platform-security-third-party/authorizing-3pa-access/).

After you approve, the browser returns to Palantir MCP and the server starts. Complete the approval within two minutes; otherwise, sign-in fails and your MCP client reports that the server could not start.

If a built-in Palantir MCP tool needs a scope that you did not approve, the tool call fails with a permission error. Your Foundry permissions and any restrictions that your administrator set in Control Panel still apply.

## Permissions

By default, Palantir MCP requests all five Palantir MCP scopes:

| Scope | Allows Palantir MCP to |
|---|---|
| `palantir-mcp:read-metadata` | Search and view projects, resources, dataset schemas, code repositories, builds, and Ontology definitions. |
| `palantir-mcp:write-metadata` | Create and edit projects, datasets, code repositories, functions, Ontology branches, and proposals. |
| `palantir-mcp:read-data` | Read the contents, files, and statistics of datasets and tables, read media sets and evaluation suites, and download datasets and models. |
| `palantir-mcp:write-data` | Write dataset files and evaluation suites, create Developer Console applications, create and configure OAuth clients, and manage website domains. |
| `palantir-mcp:execute` | Run builds and schedules, use language models, and run compute module functions. |

Palantir MCP also requests `offline_access`, which allows it to refresh its credentials without asking you to sign in again. `offline_access` does not grant access to any tools or data.

To request fewer permissions, add `--oauth-scopes` with a space-separated list of scopes. For example, to request read-only access:

```json tab="json"
"args": [
    "-y",
    "palantir-mcp",
    "--foundry-api-url",
    "https://<your-foundry-hostname>",
    "--auth=oauth",
    "--oauth-scopes",
    "palantir-mcp:read-metadata palantir-mcp:read-data"
]
```

When you change the requested scopes, Palantir MCP asks you to approve the new access in your browser the next time it starts.

The [TypeScript runner](/docs/foundry/palantir-mcp/platform-apis/#run-a-typescript-script) uses a separate OAuth grant for API calls. Palantir MCP requests API scopes when preparing a script and reuses the execution grant when it covers the required scopes. `--oauth-scopes` configures the scopes for Palantir MCP sign-in.

## Stored credentials

Palantir MCP stores OAuth credentials in the `.palantir/mcp-oauth` folder in your home directory (`~/.palantir/mcp-oauth` on macOS and Linux, and `%USERPROFILE%\.palantir\mcp-oauth` on Windows). Palantir MCP refreshes the credentials automatically, so you only sign in again if your access is revoked or expires.

The credential files are not encrypted. On macOS and Linux, Palantir MCP only uses the folder and files if they belong to your user account and other users cannot read them. On Windows, your user profile permissions protect them.

To sign out on this computer, stop Palantir MCP in your MCP client, then delete the `.palantir/mcp-oauth` folder. Palantir MCP asks you to sign in again the next time it starts.

Deleting the folder only removes credentials from your computer. To revoke the access that you granted to Palantir MCP, open **Settings > Authorized applications** in Foundry and [revoke the Palantir MCP application](/docs/foundry/platform-security-third-party/authorizing-3pa-access/#managing-authorized-applications).

## Switch back to token authentication

To return to token authentication, remove `--auth=oauth` and any `--oauth-scopes` arguments from the Palantir MCP arguments and restore the token configuration for your MCP client from the [installation instructions](/docs/foundry/palantir-mcp/installation/#2-configure-your-ide-to-use-palantir-mcp). Your OAuth credentials remain on your computer until you delete the `.palantir/mcp-oauth` folder.

If you enabled the TypeScript runner, also remove the `--typescript-runner` argument or follow the [headless token setup](/docs/foundry/palantir-mcp/platform-apis/#enable-the-typescript-runner).

## Troubleshooting

| Problem | Solution |
|---|---|
| Sign-in fails after you decline the request or close the browser. | Restart Palantir MCP from your MCP client, then approve the request in your browser. |
| The Foundry authorization page shows an error instead of the approval request. | The Palantir MCP application may not be enabled for your organization. Ask your administrator to [enable the Palantir MCP application](#1-enable-the-palantir-mcp-application-in-control-panel). |
| Palantir MCP reports that the OAuth callback port is unavailable. | Another process is using port `49152`. Close the other process, or stop other Palantir MCP sign-ins that are in progress, then restart Palantir MCP. |
| A built-in tool fails with a permission error. | The error lists the scopes that the tool needs and the scopes that were granted. If you narrowed the scopes with `--oauth-scopes`, add the missing scopes, restart Palantir MCP, and approve the new request. |
| Requests fail after your access was revoked or changed. | Delete the `.palantir/mcp-oauth` folder and restart Palantir MCP to sign in again. |
