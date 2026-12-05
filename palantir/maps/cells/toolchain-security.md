Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Toolchain: security (`toolchain-security`)

Under which identity a tool works: the scoped tokens, service users, approvals and audit of the applications, SDKs and agents that reach the Ontology.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `toolchain-security.agent-scope`: Under which identity and scope does an agent built on the Ontology reach its objects?

- decides: palantir/docs/foundry/agent-sdk/customize-agent.md:105-107 · docs copy, copied 2026-11-28 · § Ontology interaction
- decides: palantir/docs/foundry/agent-sdk/customize-agent.md:111-111 · docs copy, copied 2026-11-28 · § Apply an action
- decides: palantir/docs/foundry/agents/create-agent.md:41-41 · docs copy, copied 2026-11-28 · § Step 2: Configure the pro-code agent
- decides: palantir/docs/foundry/agents/publish-and-call.md:13-17 · docs copy, copied 2026-11-28 · § Ontology binding
- decides: palantir/docs/foundry/agents/publish-and-call.md:33-33 · docs copy, copied 2026-11-28 · § Trigger an agent from Automate (recommended)
- decides: palantir/docs/foundry/agents/scoped-permissions.md:13-23 · docs copy, copied 2026-11-19 · § How scoped permissions work
- decides: palantir/docs/foundry/architecture-center/ontology-system.md:49-51 · docs copy · § Ontology example: Medical manufacturing
- also: palantir/docs/foundry/agents/agent-templates.md:263-263 · docs copy, copied 2026-11-28 · § MCP configuration functions
- also: palantir/docs/foundry/agents/agent-templates.md:322-322 · docs copy, copied 2026-11-28 · § MCP configuration functions
- also: palantir/docs/foundry/agents/scoped-permissions.md:25-31 · docs copy, copied 2026-11-19 · § Retrieve an Ontology MCP connection
- also: palantir/docs/foundry/architecture-center/aip-architecture.md:29-29 · docs copy, copied 2026-11-20 · § AIP architecture
- also: palantir/docs/foundry/architecture-center/platforms.md:45-45 · docs copy · § Unified security architecture
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:85-85 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- said (latest): palantir/talks/devcon6/devcon6-03-ZTw66mjYATo.md:89-89 · talk transcript, devcon6 · § [10:23-11:37] Other problems: isolation, sub-agents, security, observability · not documented yet
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:89-101 · talk transcript, devcon5 · § [06:14-08:04] Outbound call to the patient · confirmed by palantir/docs/foundry/architecture-center/ontology-system.md

## `toolchain-security.deploy-token`: Which token should a CLI use to deploy the Ontology as code from outside the platform, and which token installs the CLI?

- decides: palantir/docs/foundry/superrepo/foundry-cli.md:21-23 · docs copy, copied 2026-11-28 · § Installation
- decides: palantir/docs/foundry/superrepo/foundry-cli.md:49-49 · docs copy, copied 2026-11-28 · § Step 2: Provide a token to the installer
- decides: palantir/docs/foundry/superrepo/foundry-cli.md:74-74 · docs copy, copied 2026-11-28 · § Authenticate with Foundry
- decides: palantir/docs/foundry/superrepo/prepare-first-deploy.md:56-58 · docs copy, copied 2026-12-05 · § Deploy from outside the Palantir platform
- also: palantir/docs/foundry/superrepo/foundry-cli.md:76-80 · docs copy, copied 2026-11-28 · § Authenticate with Foundry

## `toolchain-security.mcp-grants`: What must an MCP client be granted, and how is exposure limited before an external model is connected?

- decides: palantir/docs/foundry/ontology-mcp/authentication-and-authorization.md:30-32 · docs copy, copied 2026-12-05 · § Scopes and restrictions
- decides: palantir/docs/foundry/ontology-mcp/getting-started.md:11-11 · docs copy, copied 2026-12-05 · § Getting started
- decides: palantir/docs/foundry/ontology-mcp/mcp-tools-and-agent-configuration.md:52-54 · docs copy, copied 2026-11-19 · § Microsoft Copilot Studio integration
- decides: palantir/docs/foundry/ontology-mcp/overview.md:29-39 · docs copy, copied 2026-12-05 · § LLM disclaimer
- decides: palantir/docs/foundry/palantir-mcp/installation.md:15-17 · docs copy, copied 2026-11-28 · § Installation
- decides: palantir/docs/foundry/palantir-mcp/installation.md:23-25 · docs copy, copied 2026-11-28 · § 1. Enable Palantir MCP in Control Panel
- decides: palantir/docs/foundry/palantir-mcp/security.md:43-45 · docs copy, copied 2026-11-28 · § Local environment
- decides: palantir/docs/foundry/palantir-mcp/security.md:47-54 · docs copy, copied 2026-11-28 · § Local environment
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:610-618 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/ontology-mcp/authentication-and-authorization.md:11-13 · docs copy, copied 2026-12-05 · § Authentication and authorization
- also: palantir/docs/foundry/ontology-mcp/authentication-and-authorization.md:15-22 · docs copy, copied 2026-12-05 · § Supported grant types
- also: palantir/docs/foundry/ontology-mcp/debugging-with-mcp-inspector.md:21-21 · docs copy, copied 2026-12-05 · § Run MCP Inspector
- also: palantir/docs/foundry/palantir-mcp/installation.md:29-35 · docs copy, copied 2026-11-28 · § 2. Configure your IDE to use Palantir MCP
- also: palantir/docs/foundry/palantir-mcp/installation.md:52-52 · docs copy, copied 2026-11-28 · § Claude Code
- also: palantir/docs/foundry/palantir-mcp/security.md:15-22 · docs copy, copied 2026-11-28 · § Foundry platform

## `toolchain-security.oauth-or-application`: Should a tool reach the Ontology through an OAuth client or an application?

- decides: palantir/docs/foundry/developer-console/overview.md:41-41 · docs copy, copied 2026-11-20 · § Developer Console
- also: palantir/docs/foundry/developer-console/overview.md:69-69 · docs copy, copied 2026-11-20 · § OAuth and restrictions
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:48-50 · docs copy, copied 2026-11-28 · § Inside Foundry
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:56-63 · publisher writing: blog, copied 2026-11-20 · § **Application Type**
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:65-72 · publisher writing: blog, copied 2026-11-20 · § Permissions
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:74-99 · publisher writing: blog, copied 2026-11-20 · § Ontology & Resource Scopes
- also: palantir/writing/blog/building-with-palantir-aip-the-ontology-software-development-kit-823fe5ac7aae.md:103-103 · publisher writing: blog, copied 2026-11-20 · § *Review*

## `toolchain-security.platform-agent-identity`: Does an agent that changes the platform get an identity of its own, or act within the user's permissions?

- decides: palantir/docs/foundry/ai-fde/overview.md:28-28 · docs copy, copied 2026-12-05 · § How AI FDE works
- decides: palantir/docs/foundry/ai-fde/security-and-governance.md:15-26 · docs copy, copied 2026-11-20 · § Security and governance

## `toolchain-security.session-access`: Who may open an agent's sessions, and how is access to a published agent granted?

- decides: palantir/docs/foundry/agent-manager/overview.md:36-38 · docs copy, copied 2026-11-20 · § Agent Manager
- decides: palantir/docs/foundry/ai-fde/security-and-governance.md:46-48 · docs copy, copied 2026-11-20 · § Security and governance
- decides: palantir/docs/foundry/aip/agent-stack.md:78-82 · docs copy, copied 2026-11-20 · § Events and state transitions
