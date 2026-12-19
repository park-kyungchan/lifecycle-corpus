---
title: "Documentation | Palantir MCP > Platform APIs and TypeScript scripts"
source_url: "https://www.palantir.com/docs/foundry/palantir-mcp/platform-apis/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Platform APIs and TypeScript scripts

With Palantir MCP running locally, your agent can find Foundry Platform API operations and use the TypeScript Platform SDK to call them. The optional TypeScript runner lets your agent run short SDK scripts through Palantir MCP.

## Find API operations

To enable API discovery, use a Foundry enrollment that provides Palantir MCP version `0.581.0` or later. Add `--platform-apis` to the server arguments in your [MCP client configuration](/docs/foundry/palantir-mcp/installation/#2-configure-your-ide-to-use-palantir-mcp), then restart the server.

Your agent uses `search_tools` with `kind: "apis"` and a query such as `get dataset metadata`. The search returns matching operation IDs. The agent can pass an operation ID to `describe_platform_api` to get the SDK package and version, the TypeScript signature, and, when available, the required OAuth scopes and a code example.

To use the reference in your own TypeScript environment, install the SDK package version shown in the reference and provide credentials for your script. Learn more about the [Foundry Platform SDK](/docs/foundry/api/v2/general/overview/sdks/).

## Enable the TypeScript runner

For the OAuth workflow below, your Foundry enrollment must provide Palantir MCP version `0.593.0` or later. An administrator must enable data access for local Palantir MCP in Control Panel. The Palantir MCP application must also be allowed to request the API scopes used by your script.

Follow the [OAuth authentication setup](/docs/foundry/palantir-mcp/oauth-authentication/), then add `--platform-apis` and `--typescript-runner` to your existing server arguments. For example, when your server command is `npx`, configure the following arguments and replace `<your-foundry-hostname>` with your Foundry hostname.

```json tab="json"
[
    "-y",
    "palantir-mcp",
    "--foundry-api-url",
    "https://<your-foundry-hostname>",
    "--auth=oauth",
    "--platform-apis",
    "--typescript-runner"
]
```

For headless local use on Palantir MCP version `0.591.0` or later, replace `--auth=oauth` with `--non-interactive` and set `FOUNDRY_TOKEN` in the server environment to an existing Foundry token with the permissions required by the script.

## Run a TypeScript script

After restarting Palantir MCP, try a read-only task. Replace `<dataset-rid>` with the resource identifier (RID) of a dataset you can access.

```plaintext
Use the Foundry Platform SDK to retrieve the metadata for dataset <dataset-rid>.
Find the operation with Palantir MCP, then use the TypeScript runner to print its name.
```

1. The agent searches for the operation and retrieves its TypeScript reference.
2. The agent calls `run_typescript` with `action: "prepare"`, the TypeScript source, and the operation IDs used by the script. The script can use the supplied SDK client and return output with `console.log`. Preparation type-checks the script and, in OAuth mode, requests browser approval if the execution grant is missing or needs additional scopes. Use the same Foundry account you used to sign in to Palantir MCP.
3. When preparation returns `ready`, the agent calls `run_typescript` with `action: "execute"` and the returned `planId`. A plan runs once and expires five minutes after preparation creates it.

Scripts run on your computer with the local permissions of the user running Palantir MCP. The supplied SDK client calls Foundry directly using the execution credential. API calls can change Foundry resources within that credential's permissions. If a script fails, review the reported API calls and verify the state of affected resources before retrying.
