Rendered by `python3 -I -B ci/check_anthropic.py --render` from anthropic/index/concepts.json, anthropic/index/decisions.jsonl, anthropic/index/routes.jsonl and anthropic/index/conflicts.jsonl; do not edit it by hand.

# Operations: security, cost, governance, deployment, observability (`operations`)

Running Claude in an organisation: security and containment of agents, cost and pricing, governance and admin controls, deployment (cloud platforms, self-hosting, enterprise), observability and monitoring, code review and the software lifecycle around agents.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the passage of an Anthropic post that decides it; also: a passage that adds to it; within a role, the newest post first. Each class names the kind of post and its published date. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict; the
  conflicts of this cell close the map.

## `operations.admin-controls`: Which admin controls govern Claude Code and Claude in an organisation?

- decides: anthropic/writing/resources/articles/claude-enterprise-security-updates.md:20-30 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05 · § Security center: review your Claude security settings in one place
- decides: anthropic/writing/resources/articles/claude-enterprise-security-updates.md:53-59 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05 · § Access controls: member sign-out and shadow IT prevention
- also: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:433-445 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Which settings apply
- also: anthropic/writing/resources/articles/claude-code-and-new-admin-controls-for-business-plans.md:34-41 · Anthropic writing: resource article, published 2025-08-20, copied 2026-12-05 · § Admin control and management

## `operations.agent-identity`: What identity should an agent act under (agent identity, workload identity federation)?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:115-121 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Risk 1: Leaked credentials and privilege abuse
- decides: anthropic/writing/resources/articles/agent-identity-access-model.md:33-37 · Anthropic writing: resource article, published 2026-06-24, copied 2026-12-05 · § Claude acts as itself
- decides: anthropic/writing/resources/articles/workload-identity-federation.md:16-22 · Anthropic writing: resource article, published 2026-06-17, copied 2026-12-05 · § How Workload Identity Federation works
- also: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:47-55 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § The agentic identity spectrum

## `operations.ci-load`: How should CI keep up with agentic coding (test impact analysis)?

- decides: anthropic/writing/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic.md:36-43 · Anthropic writing: resource article, published 2026-09-14, copied 2026-12-05 · § The test impact analysis architecture
- decides: anthropic/writing/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic.md:118-130 · Anthropic writing: resource article, published 2026-09-14, copied 2026-12-05 · § What I would do differently
- also: anthropic/writing/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic.md:20-24 · Anthropic writing: resource article, published 2026-09-14, copied 2026-12-05 · § AI is evolving CI

## `operations.ciso`: How should a security team assess and approve agentic AI use cases?

- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:32-41 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Four questions to assess agentic AI risk
- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:124-132 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Getting started with agentic AI security
- also: anthropic/writing/resources/articles/uber-s-ciso-on-building-an-insider-threat-program-for-ai.md:48-54 · Anthropic writing: resource article, published 2026-10-13, copied 2026-12-05 · § Uber's CISO on building an insider threat program for AI
- also: anthropic/writing/resources/articles/preparing-your-security-program-for-ai-accelerated-offense.md:26-33 · Anthropic writing: resource article, published 2026-04-10, copied 2026-12-05 · § 1. Close your patch gap

## `operations.cloud-deployment`: Should Claude be used through Anthropic directly or a cloud platform (Bedrock, Google Cloud, Foundry)?

- decides: anthropic/writing/resources/articles/new-ways-to-build-with-claude-on-aws.md:40-47 · Anthropic writing: resource article, published 2026-12-02, copied 2026-12-05 · § Other ways to build with Claude and AWS
- decides: anthropic/writing/resources/articles/claude-models-on-google-cloud-anthropic-managed.md:64-70 · Anthropic writing: resource article, published 2026-10-22, copied 2026-12-05 · § Two paths to build with Claude
- also: anthropic/writing/resources/articles/claude-in-microsoft-foundry.md:62-64 · Anthropic writing: resource article, published 2026-06-29, copied 2026-12-05 · § Run Claude in Azure, operated by Anthropic
- also: anthropic/writing/resources/articles/claude-platform-on-aws.md:55-61 · Anthropic writing: resource article, published 2026-05-11, copied 2026-12-05 · § Choosing the right path for developers

## `operations.compliance-audit`: How is Claude activity audited (Compliance API)?

- decides: anthropic/writing/resources/articles/compliance-api-cowork-and-claude-code.md:12-22 · Anthropic writing: resource article, published 2026-08-11, copied 2026-12-05 · § Compliance API coverage extends to Claude Cowork and Claude Code
  - conflict `operations.compliance-api-cowork-coverage`: Whether Claude Cowork activity is captured by the Compliance API.
    - Cowork activity not currently captured in the Compliance API; use the OpenTelemetry stream · anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:102-102 · 2026-07-17 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05
    - Compliance API covers Cowork and Claude Code sessions (beta, then GA on 2026-08-26) · anthropic/writing/resources/articles/compliance-api-cowork-and-claude-code.md:12-18 · 2026-08-11 · Anthropic writing: resource article, published 2026-08-11, copied 2026-12-05
    - current: Compliance API covers Cowork (desktop, web, mobile) and Claude Code (CLI, desktop), generally available. Why: The later dated post (2026-08-11, updated 2026-08-26) announces the coverage that the 2026-07-17 guide said was missing.
- decides: anthropic/writing/resources/articles/claude-platform-compliance-api.md:22-33 · Anthropic writing: resource article, published 2026-03-30, copied 2026-12-05 · § Audit logging for your organization
- also: anthropic/writing/resources/articles/compliance-api-cowork-and-claude-code.md:29-31 · Anthropic writing: resource article, published 2026-08-11, copied 2026-12-05 · § How it works
- also: anthropic/writing/resources/articles/compliance-api-security-partners.md:18-31 · Anthropic writing: resource article, published 2026-05-21, copied 2026-12-05 · § How it works

## `operations.containment`: How does Anthropic contain agents (sandbox, network egress, credentials), and what should a host copy?

- decides: anthropic/writing/engineering/how-we-contain-claude.md:40-44 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Three types of risk, three components of defense
- decides: anthropic/writing/engineering/how-we-contain-claude.md:194-204 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Summary
- also: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:280-288 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § 04 Enforcing fixed boundaries

## `operations.cost-control`: How should spend on Claude be seen and capped?

- decides: anthropic/writing/resources/articles/how-to-manage-costs-and-demonstrate-roi-for-claude-code-on-google-cloud.md:51-64 · Anthropic writing: resource article, published 2026-10-27, copied 2026-12-05 · § Lever 1: Control
- decides: anthropic/writing/resources/articles/a-guide-to-cost-visibility-and-control-in-claude.md:18-25 · Anthropic writing: resource article, published 2026-08-04, copied 2026-12-05 · § Useful ways to think about cost
- decides: anthropic/writing/resources/articles/a-guide-to-cost-visibility-and-control-in-claude.md:42-50 · Anthropic writing: resource article, published 2026-08-04, copied 2026-12-05 · § How to see and control your spend
- also: anthropic/writing/resources/articles/a-guide-to-cost-visibility-and-control-in-claude.md:60-71 · Anthropic writing: resource article, published 2026-08-04, copied 2026-12-05 · § Controls for building on the API
- also: anthropic/writing/resources/articles/giving-admins-more-visibility-and-control-over-claude-usage-and-spend.md:32-38 · Anthropic writing: resource article, published 2026-07-02, copied 2026-12-05 · § Controls for managing spend

## `operations.credentials`: Where should credentials live so a compromised agent cannot leak them?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:107-113 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Risk 1: Leaked credentials and privilege abuse
- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:98-98 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Case study: Claude Cowork
- also: anthropic/writing/resources/articles/self-hosted-claude-managed-agents.md:38-40 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Designed for agent security
- also: anthropic/writing/engineering/claude-code-sandboxing.md:62-66 · Anthropic writing: engineering post, published 2025-10-20, copied 2026-12-05 · § Claude Code on the web: running Claude Code securely in the cloud

## `operations.data-retention`: What data retention options exist (zero data retention, Enterprise Frontier Safeguards)?

- decides: anthropic/writing/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards.md:64-70 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § How EFS provides automated safety monitoring with ZDR
- decides: anthropic/writing/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards.md:80-86 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Zero data retention and EFS
- also: anthropic/writing/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards.md:90-96 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Zero data retention and EFS
- also: anthropic/writing/news/enterprise-frontier-safeguards.md:24-30 · Anthropic writing: news, published 2026-09-01, copied 2026-12-05 · § Solving the dilemma of frontier security

## `operations.dlp`: How can sensitive data be stopped before it reaches Claude (inference hooks, DLP)?

- decides: anthropic/writing/resources/articles/claude-enterprise-security-updates.md:32-41 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05 · § Inference hooks
  - conflict `operations.inference-hooks-status`: The release status of inference hooks for Claude Enterprise.
    - beta · anthropic/writing/resources/articles/claude-enterprise-inference-hooks.md:34-36 · 2026-08-05 · Anthropic writing: resource article, published 2026-08-05, copied 2026-12-05
    - generally available (prompt hooks and pre-tool-call hooks) · anthropic/writing/resources/articles/claude-enterprise-security-updates.md:32-41 · 2026-11-05 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05
    - current: generally available. Why: The later dated post (2026-11-05) states both kinds of inference hooks are now generally available.
- decides: anthropic/writing/resources/articles/claude-enterprise-inference-hooks.md:18-24 · Anthropic writing: resource article, published 2026-08-05, copied 2026-12-05 · § How inference hooks works
- also: anthropic/writing/resources/articles/claude-enterprise-inference-hooks.md:26-32 · Anthropic writing: resource article, published 2026-08-05, copied 2026-12-05 · § Ways to use inference hooks

## `operations.extension-vetting`: How should MCP servers, plugins and skills be vetted before an agent loads them?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:127-139 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Risk 2: Unvetted dependencies and extensions
- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:133-133 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Risk 2: Unvetted dependencies and extensions
- also: anthropic/writing/engineering/how-we-contain-claude.md:80-84 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Risk we missed: Everything before the trust dialog
- also: anthropic/writing/engineering/how-we-contain-claude.md:174-176 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Trusting what the agent reads

## `operations.high-stakes-approval`: Which agent actions should still require a person to approve them?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:268-278 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Approving high-stakes actions
- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:96-96 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Case study: Claude Cowork
- also: anthropic/writing/engineering/how-we-contain-claude.md:22-22 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § How we contain Claude across products
- also: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:413-413 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Best practices regardless of classifier use

## `operations.mcp-auth`: How should authorization for MCP connectors be managed centrally?

- decides: anthropic/writing/resources/articles/enterprise-managed-auth.md:24-30 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § How it works
- decides: anthropic/writing/resources/articles/enterprise-managed-auth.md:30-30 · Anthropic writing: resource article, published 2026-06-18, copied 2026-12-05 · § How it works
- also: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:94-94 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Case study: Claude Cowork
- also: anthropic/writing/engineering/how-we-contain-claude.md:176-176 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Trusting what the agent reads

## `operations.measure-roi`: How should the impact of Claude Code on an organisation be measured?

- decides: anthropic/writing/resources/articles/understanding-the-business-value-of-claude-code.md:33-37 · Anthropic writing: resource article, published 2026-12-03, copied 2026-12-05 · § Understanding the business value of Claude Code
- decides: anthropic/writing/resources/articles/how-to-manage-costs-and-demonstrate-roi-for-claude-code-on-google-cloud.md:94-104 · Anthropic writing: resource article, published 2026-10-27, copied 2026-12-05 · § Lever 3: Prove
- decides: anthropic/writing/resources/articles/how-to-manage-costs-and-demonstrate-roi-for-claude-code-on-google-cloud.md:118-120 · Anthropic writing: resource article, published 2026-10-27, copied 2026-12-05 · § Define your unit of work
- also: anthropic/writing/resources/articles/understanding-the-business-value-of-claude-code.md:22-22 · Anthropic writing: resource article, published 2026-12-03, copied 2026-12-05 · § Understanding the business value of Claude Code
- also: anthropic/writing/resources/articles/contribution-metrics.md:30-38 · Anthropic writing: resource article, published 2026-01-29, copied 2026-12-05 · § Measure velocity with Claude Code

## `operations.misuse-threats`: What misuse of agents has Anthropic seen (AI-orchestrated attacks), and what defends against it?

- decides: anthropic/writing/news/AI-enabled-cyber-threats-mitre-attack.md:40-42 · Anthropic writing: news, published 2026-06-03, copied 2026-12-05 · § Why it’s harder to assess an actor’s threat level
- decides: anthropic/writing/news/disrupting-AI-espionage.md:66-68 · Anthropic writing: news, published 2025-11-13, copied 2026-12-05 · § Cybersecurity implications
- also: anthropic/writing/news/AI-enabled-cyber-threats-mitre-attack.md:28-32 · Anthropic writing: news, published 2026-06-03, copied 2026-12-05 · § How AI makes attackers more dangerous
- also: anthropic/writing/news/disrupting-AI-espionage.md:56-58 · Anthropic writing: news, published 2025-11-13, copied 2026-12-05 · § How the cyberattack worked

## `operations.observability`: How should agents on the Claude Platform be observed and debugged?

- decides: anthropic/writing/resources/articles/agent-observability-on-the-claude-platform.md:16-20 · Anthropic writing: resource article, published 2026-10-14, copied 2026-12-05 · § Trace agents with OpenTelemetry
- decides: anthropic/writing/resources/articles/agent-observability-on-the-claude-platform.md:36-40 · Anthropic writing: resource article, published 2026-10-14, copied 2026-12-05 · § Get started
- also: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:102-102 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Case study: Claude Cowork
  - conflict `operations.compliance-api-cowork-coverage`: Whether Claude Cowork activity is captured by the Compliance API.
    - Cowork activity not currently captured in the Compliance API; use the OpenTelemetry stream · anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:102-102 · 2026-07-17 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05
    - Compliance API covers Cowork and Claude Code sessions (beta, then GA on 2026-08-26) · anthropic/writing/resources/articles/compliance-api-cowork-and-claude-code.md:12-18 · 2026-08-11 · Anthropic writing: resource article, published 2026-08-11, copied 2026-12-05
    - current: Compliance API covers Cowork (desktop, web, mobile) and Claude Code (CLI, desktop), generally available. Why: The later dated post (2026-08-11, updated 2026-08-26) announces the coverage that the 2026-07-17 guide said was missing.
- also: anthropic/writing/resources/articles/observability-for-developers-building-connectors.md:14-20 · Anthropic writing: resource article, published 2026-06-08, copied 2026-12-05 · § Monitor, debug, and improve connectors

## `operations.on-premises`: Can Claude run on premises or inside the customer's perimeter?

- decides: anthropic/writing/resources/articles/run-claude-on-premises-via-AWS-AI-factories.md:14-24 · Anthropic writing: resource article, published 2026-12-02, copied 2026-12-05 · § Run Claude on premises via AWS AI Factories
- decides: anthropic/writing/resources/articles/self-hosted-claude-managed-agents.md:18-26 · Anthropic writing: resource article, published 2026-11-12, copied 2026-12-05 · § Run your agent control plane in your own environment
- also: anthropic/writing/resources/articles/run-claude-on-premises-via-AWS-AI-factories.md:34-36 · Anthropic writing: resource article, published 2026-12-02, copied 2026-12-05 · § Get started

## `operations.pilot-to-production`: How should an organisation move AI from pilot to production?

- decides: anthropic/writing/resources/articles/deploying-ai-from-pilot-to-production.md:14-18 · Anthropic writing: resource article, published 2026-09-14, copied 2026-12-05 · § Deploying AI from pilot to production
- decides: anthropic/writing/resources/articles/deploying-ai-from-pilot-to-production.md:22-28 · Anthropic writing: resource article, published 2026-09-14, copied 2026-12-05 · § Deploying AI from pilot to production
- also: anthropic/writing/resources/guides/the-enterprise-ai-transformation-guide--launch-a-pilot.md:26-29 · Anthropic writing: resource guide, undated, copied 2026-12-05 · § Choose initial projects carefully

## `operations.prompt-injection`: How should an agent be defended against prompt injection?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:157-177 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § Risk 4: Prompt injection
- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:100-100 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Case study: Claude Cowork
- decides: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:409-419 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Best practices regardless of classifier use
- also: anthropic/writing/engineering/how-we-contain-claude.md:172-180 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05 · § Trusting what the agent reads
- also: anthropic/writing/resources/articles/best-practices-for-computer-and-browser-use-with-claude.md:385-389 · Anthropic writing: resource article, published 2026-05-13, copied 2026-12-05 · § Using Claude’s built-in classifiers
- also: anthropic/writing/research/prompt-injection-defenses.md:32-58 · Anthropic writing: research post, published 2025-11-24, copied 2026-12-05 · § Claude's progress on browser use robustness

## `operations.rollout`: How should agentic coding be rolled out across an engineering organisation?

- decides: anthropic/writing/resources/articles/a-guide-to-cost-visibility-and-control-in-claude.md:44-46 · Anthropic writing: resource article, published 2026-08-04, copied 2026-12-05 · § How to see and control your spend
- decides: anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:41-41 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05 · § Four questions to assess agentic AI risk
- decides: anthropic/writing/resources/articles/running-an-ai-native-engineering-org.md:63-71 · Anthropic writing: resource article, published 2026-06-03, copied 2026-12-05 · § How we rolled out our new norms
- also: anthropic/writing/resources/articles/running-an-ai-native-engineering-org.md:73-81 · Anthropic writing: resource article, published 2026-06-03, copied 2026-12-05 · § How to know your new processes are sticking
- also: anthropic/writing/resources/articles/scaling-agentic-coding.md:46-50 · Anthropic writing: resource article, published 2025-10-15, copied 2026-12-05 · § Start with super users

## `operations.securing-coding-agents`: How should an enterprise secure coding agents?

- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:409-419 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § 05 Enforcing policy
- decides: anthropic/writing/resources/articles/enterprise-guide-to-securing-coding-agents.md:447-465 · Anthropic writing: resource article, published 2026-11-23, copied 2026-12-05 · § 06 Getting started
- also: anthropic/writing/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle.md:180-192 · Anthropic writing: resource article, published 2026-07-21, copied 2026-12-05 · § Governance

## `operations.security-review`: How should Claude review code for security (security reviews, Claude Security)?

- decides: anthropic/writing/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes.md:20-26 · Anthropic writing: resource article, published 2026-10-21, copied 2026-12-05 · § Continuous monitoring keeps up with your code
- decides: anthropic/writing/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes.md:36-42 · Anthropic writing: resource article, published 2026-10-21, copied 2026-12-05 · § Your team’s knowledge shapes the scan
- also: anthropic/writing/news/claude-code-security.md:28-30 · Anthropic writing: news, published 2026-02-20, copied 2026-12-05 · § How Claude Code Security works
- also: anthropic/writing/resources/articles/automate-security-reviews-with-claude-code.md:32-41 · Anthropic writing: resource article, published 2025-08-06, copied 2026-12-05 · § Automate security reviews for new pull requests

## `operations.usage-policy`: What does the current Usage Policy require or forbid for agentic and high-risk use?

- decides: anthropic/writing/news/2026-usage-policy-update.md:34-38 · Anthropic writing: news, published 2026-10-08, copied 2026-12-05 · § More precise language on surveillance and law enforcement
- decides: anthropic/writing/news/2026-usage-policy-update.md:40-44 · Anthropic writing: news, published 2026-10-08, copied 2026-12-05 · § Clearer requirements for high-risk use cases
- decides: anthropic/writing/news/2026-usage-policy-update.md:46-46 · Anthropic writing: news, published 2026-10-08, copied 2026-12-05 · § Clearer requirements for high-risk use cases
- also: anthropic/writing/news/usage-policy-update.md:18-26 · Anthropic writing: news, published 2025-08-15, copied 2026-12-05 · § Addressing cybersecurity and agentic use

## `operations.zero-trust`: How does zero trust apply to AI agents?

- decides: anthropic/writing/resources/articles/zero-trust-for-ai-agents.md:14-20 · Anthropic writing: resource article, published 2026-05-27, copied 2026-12-05 · § Zero Trust for AI agents
- also: anthropic/writing/resources/guides/zero-trust-for-ai-agents--the-principles-behind-zero-trust.md:30-34 · Anthropic writing: resource guide, undated, copied 2026-12-05 · § A design test: impossible, not tedious

## Conflict `operations.claude-security-release`: The release stage, audience and model of Claude (Code) Security.

- Claude Code Security: limited research preview for Enterprise and Team customers · anthropic/writing/news/claude-code-security.md:12-18 · 2026-02-20 · Anthropic writing: news, published 2026-02-20, copied 2026-12-05
- Claude Security (renamed): public beta for Claude Enterprise customers, scans with Opus 4.7 · anthropic/writing/resources/articles/claude-security-public-beta.md:12-26 · 2026-04-30 · Anthropic writing: resource article, published 2026-04-30, copied 2026-12-05
- public beta for Enterprise, powered by the full model family including Claude Mythos, continuous scanning · anthropic/writing/resources/articles/claude-security-now-scans-continuously-and-tracks-fixes.md:12-18 · 2026-10-21 · Anthropic writing: resource article, published 2026-10-21, copied 2026-12-05
- current: Claude Security in public beta for Claude Enterprise, powered by the full model family including Claude Mythos, with continuous scans. Why: The latest dated post (2026-10-21) describes the current version; the earlier preview (Enterprise and Team) and Opus 4.7-only descriptions are superseded.

## Conflict `operations.compliance-api-cowork-coverage`: Whether Claude Cowork activity is captured by the Compliance API.

- Cowork activity not currently captured in the Compliance API; use the OpenTelemetry stream · anthropic/writing/resources/articles/ciso-guide-to-agentic-ai.md:102-102 · 2026-07-17 · Anthropic writing: resource article, published 2026-07-17, copied 2026-12-05
- Compliance API covers Cowork and Claude Code sessions (beta, then GA on 2026-08-26) · anthropic/writing/resources/articles/compliance-api-cowork-and-claude-code.md:12-18 · 2026-08-11 · Anthropic writing: resource article, published 2026-08-11, copied 2026-12-05
- current: Compliance API covers Cowork (desktop, web, mobile) and Claude Code (CLI, desktop), generally available. Why: The later dated post (2026-08-11, updated 2026-08-26) announces the coverage that the 2026-07-17 guide said was missing.

## Conflict `operations.cowork-vm-edr`: Whether a customer EDR sensor can see inside the Claude Cowork virtual machine.

- No: VM isolation keeps host EDR out; mitigation is pull-based OTLP log export · anthropic/writing/engineering/how-we-contain-claude.md:134-138 · 2026-05-25 · Anthropic writing: engineering post, published 2026-05-25, copied 2026-12-05
- Yes: admins can run their EDR sensor inside the Cowork VM (beta, detection mode) · anthropic/writing/resources/articles/claude-enterprise-security-updates.md:61-67 · 2026-11-05 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05
- current: Admins can run their organization's EDR sensor inside the local Cowork VM (beta, macOS and Windows, detection mode; not cloud sessions). Why: The later dated post (2026-11-05) announces the EDR integration that closes the gap described on 2026-05-25.

## Conflict `operations.inference-hooks-status`: The release status of inference hooks for Claude Enterprise.

- beta · anthropic/writing/resources/articles/claude-enterprise-inference-hooks.md:34-36 · 2026-08-05 · Anthropic writing: resource article, published 2026-08-05, copied 2026-12-05
- generally available (prompt hooks and pre-tool-call hooks) · anthropic/writing/resources/articles/claude-enterprise-security-updates.md:32-41 · 2026-11-05 · Anthropic writing: resource article, published 2026-11-05, copied 2026-12-05
- current: generally available. Why: The later dated post (2026-11-05) states both kinds of inference hooks are now generally available.

## Conflict `operations.usage-policy-campaign-targeting`: Whether the Usage Policy prohibits personalized voter and campaign targeting as such.

- Prohibited: restrictions cover use cases that involve voter and campaign targeting · anthropic/writing/news/usage-policy-update.md:28-32 · 2025-08-15 · Anthropic writing: news, published 2025-08-15, copied 2026-12-05
- Blanket prohibition on personalized vote and campaign targeting removed; only deceptive targeting or misuse of voter data stays prohibited · anthropic/writing/news/2026-usage-policy-update.md:24-28 · 2026-10-08 · Anthropic writing: news, published 2026-10-08, copied 2026-12-05
- current: No blanket prohibition; deceptive targeting and misuse of voters' personal data remain prohibited (policy effective November 12). Why: The later dated Usage Policy update (2026-10-08) explicitly removes the earlier blanket prohibition.
