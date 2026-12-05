Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/agents

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/agents/agent-templates.md · Documentation | Core concepts > Pro-code agent templates · copied 2026-11-28 · 327 lines
  - 13 Supported templates · 23 Project structure · 52 Customize your pro-code agent · 54 › System prompt · 58 › Agent arguments · 73 › Custom tools · 129 › Agent loop · 228 Add OSDK and OMCP to your pro-code agent · 232 › Ontology SDK · 247 › Ontology MCP · 253 MCP configuration functions · 324 Next steps
- palantir/docs/foundry/agents/branching.md · Documentation | Core concepts > Develop pro-code agents on a global branch · copied 2026-11-28 · 75 lines
  - 23 Prerequisites · 31 Add an agent repository to a global branch · 41 Test an agent on a global branch · 49 Publish an agent on a global branch · 66 Merge an agent from a global branch · 72 Next steps
- palantir/docs/foundry/agents/build-agent-continue.md · Documentation | How-to guides > Build a pro-code agent with Continue · copied 2026-11-28 · 65 lines
  - 15 Capabilities · 23 Prerequisites · 31 Build your agent · 41 Manage the SDK and OMCP scope · 51 Publish your agent · 61 Next steps
- palantir/docs/foundry/agents/create-agent.md · Documentation | How-to guides > Build a pro-code agent in Foundry · copied 2026-11-28 · 126 lines
  - 13 Prerequisites · 20 Step 1: Create the pro-code agent · 39 Step 2: Configure the pro-code agent · 53 Step 3: Define the pro-code agent's logic · 76 Step 4: Test the pro-code agent locally · 93 Step 5: Publish the pro-code agent · 104 Step 6: Run the pro-code agent · 110 Log and debug the agent · 123 Next steps
- palantir/docs/foundry/agents/overview.md · Pro-code agents · copied 2026-11-19 · 39 lines
  - 17 How pro-code agents work · 27 Key capabilities · 36 Next steps
- palantir/docs/foundry/agents/publish-and-call.md · Documentation | Core concepts > Publish and call a pro-code agent · copied 2026-11-28 · 59 lines
  - 13 Ontology binding · 19 Agent API name · 23 Publish a pro-code agent · 27 Trigger a pro-code agent · 31 › Trigger an agent from Automate (recommended) · 35 › Trigger an agent from Workshop, Ontology SDK, or Ontology actions · 45 Pass arguments to a pro-code agent · 57 Next steps
- palantir/docs/foundry/agents/scoped-permissions.md · Scoped permissions for pro-code agents · copied 2026-11-19 · 37 lines
  - 13 How scoped permissions work · 25 Retrieve an Ontology MCP connection · 29 Retrieve an OSDK client · 33 Next steps
- palantir/docs/foundry/agents/sources.md · Documentation | Core concepts > Connect pro-code agents to external systems · copied 2026-11-28 · 56 lines
  - 22 Read source credentials · 53 Next steps
- palantir/docs/foundry/agents/use-cases.md · Documentation | Pro-code agents > Use cases for pro-code agents · copied 2026-11-28 · 42 lines
  - 15 Ontology data agents · 19 › Example: Claims dispute agent · 23 Platform resource agents · 27 › Example: Build-fixing agent · 31 Migration agents · 35 › Example: Legacy migration agent · 39 Next steps
