Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl and palantir/index/routes.jsonl; do not edit it by hand.

# Toolchain: action (`toolchain-action`) (part 1 of 2)

How a change reaches the Ontology and its consumers: change management with branches and review, delivery of a release, and MCP through which agents call the Ontology's actions and functions.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`.

Part 1 of 2, listed in palantir/maps/cells/toolchain-action.md; next palantir/maps/cells/toolchain-action-02.md.

## `toolchain-action.agent-branch`: How is an agent developed on a branch: which of its reads, writes, schema and tools follow the branch, and how is it published there?

- decides: palantir/docs/foundry/agents/branching.md:15-15 · docs copy, copied 2026-11-28 · § Develop pro-code agents on a global branch
- decides: palantir/docs/foundry/agents/branching.md:17-17 · docs copy, copied 2026-11-28 · § Develop pro-code agents on a global branch
- decides: palantir/docs/foundry/agents/branching.md:19-21 · docs copy, copied 2026-11-28 · § Develop pro-code agents on a global branch
- decides: palantir/docs/foundry/agents/branching.md:43-43 · docs copy, copied 2026-11-28 · § Test an agent on a global branch
- decides: palantir/docs/foundry/agents/branching.md:47-47 · docs copy, copied 2026-11-28 · § Test an agent on a global branch
- decides: palantir/docs/foundry/agents/branching.md:49-60 · docs copy, copied 2026-11-28 · § Publish an agent on a global branch
- decides: palantir/docs/foundry/agents/branching.md:62-64 · docs copy, copied 2026-11-28 · § Publish an agent on a global branch
- also: palantir/docs/foundry/agents/branching.md:66-70 · docs copy, copied 2026-11-28 · § Merge an agent from a global branch

## `toolchain-action.branch-access`: Who may manage, see and merge a branch of the Ontology, and do a branch's roles grant edits on the resources on it?

- decides: palantir/docs/foundry/global-branching/branch-security.md:11-19 · docs copy, copied 2026-11-28 · § Branch security
- decides: palantir/docs/foundry/global-branching/branch-security.md:34-36 · docs copy, copied 2026-11-28 · § Owner
- decides: palantir/docs/foundry/global-branching/branch-security.md:50-52 · docs copy, copied 2026-11-28 · § Merge permissions
- decides: palantir/docs/foundry/global-branching/branch-security.md:64-66 · docs copy, copied 2026-11-28 · § Organizations
- decides: palantir/docs/foundry/global-branching/branch-security.md:68-74 · docs copy, copied 2026-11-28 · § Organizations
- also: palantir/docs/foundry/global-branching/branch-security.md:32-32 · docs copy, copied 2026-11-28 · § Owner

## `toolchain-action.branch-action-run`: What must be indexed on a branch before an action runs there, and do its webhooks, external calls and notifications run?

- decides: palantir/docs/foundry/action-types/branching-action-types.md:21-21 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/action-types/branching-action-types.md:29-31 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/action-types/branching-action-types.md:43-43 · docs copy, copied 2026-11-28 · § Uploading media on a branch
- decides: palantir/docs/foundry/action-types/branching-action-types.md:53-53 · docs copy, copied 2026-11-28 · § Webhooks
- decides: palantir/docs/foundry/action-types/branching-action-types.md:65-67 · docs copy, copied 2026-11-28 · § Webhooks
- decides: palantir/docs/foundry/action-types/branching-action-types.md:71-71 · docs copy, copied 2026-11-28 · § Functions with external calls
- decides: palantir/docs/foundry/action-types/branching-action-types.md:81-83 · docs copy, copied 2026-11-28 · § Functions with external calls
- decides: palantir/docs/foundry/action-types/branching-action-types.md:87-87 · docs copy, copied 2026-11-28 · § Notifications
- decides: palantir/docs/foundry/agents/branching.md:45-45 · docs copy, copied 2026-11-28 · § Test an agent on a global branch
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:76-76 · docs copy, copied 2026-11-28 · § Indexing object types on a branch
- also: palantir/docs/foundry/ontologies/review-ontology-proposals.md:50-50 · docs copy, copied 2026-11-28 · § Preview status

## `toolchain-action.branch-function`: How is a function developed and published on a branch, and which of its versions reach main when the branch merges?

- decides: palantir/docs/foundry/functions/branching-functions.md:11-11 · docs copy, copied 2026-11-28 · § Branching functions
- decides: palantir/docs/foundry/functions/branching-functions.md:27-27 · docs copy, copied 2026-11-28 · § Developing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:31-31 · docs copy, copied 2026-11-28 · § Developing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:37-39 · docs copy, copied 2026-11-28 · § Developing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:41-43 · docs copy, copied 2026-11-28 · § Developing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:49-49 · docs copy, copied 2026-11-28 · § Direct model deployment functions
- decides: palantir/docs/foundry/functions/branching-functions.md:57-57 · docs copy, copied 2026-11-28 · § Conflict resolution and rebasing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:61-61 · docs copy, copied 2026-11-28 · § Conflict resolution and rebasing functions
- decides: palantir/docs/foundry/functions/branching-functions.md:65-69 · docs copy, copied 2026-11-28 · § Merging
- decides: palantir/docs/foundry/functions/local-sdks.md:11-11 · docs copy, copied 2026-11-28 · § Local Ontology SDKs
- decides: palantir/docs/foundry/global-branching/integrations.md:42-42 · docs copy, copied 2026-11-28 · § Notable limitations
- decides: palantir/docs/foundry/logic/branching-logic.md:34-36 · docs copy, copied 2026-11-28 · § Publish on a branch
- decides: palantir/docs/foundry/logic/branching-logic.md:100-104 · docs copy, copied 2026-11-28 · § Known limitations

## `toolchain-action.branch-lifetime`: When is a branch's Ontology data de-indexed and deleted?

- decides: palantir/docs/foundry/global-branching/core-concepts.md:138-151 · docs copy, copied 2026-12-05 · § Merge a proposal
- also: palantir/docs/foundry/global-branching/branch-security.md:86-90 · docs copy, copied 2026-11-28 · § Space
- also: palantir/docs/foundry/global-branching/core-concepts.md:155-159 · docs copy, copied 2026-12-05 · § Branch lifecycle
- also: palantir/docs/foundry/global-branching/core-concepts.md:161-163 · docs copy, copied 2026-12-05 · § Preventing branch inactivity
- also: palantir/docs/foundry/global-branching/core-concepts.md:162-174 · docs copy, copied 2026-12-05 · § Preventing branch inactivity

## `toolchain-action.branch-or-release`: Should a change to the Ontology be developed on a branch or promoted across environments by release management, and how do they combine?

- decides: palantir/docs/foundry/global-branching/overview.md:25-29 · docs copy, copied 2026-11-28 · § Global Branching vs. release management
- also: palantir/docs/foundry/global-branching/overview.md:31-31 · docs copy, copied 2026-11-28 · § Global Branching vs. release management

## `toolchain-action.branch-rebase`: How does a branch with Ontology changes take in the changes of main, and when must a conflict keep main's side?

- decides: palantir/docs/foundry/logic/branching-logic.md:105-105 · docs copy, copied 2026-11-28 · § Known limitations
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:92-94 · docs copy, copied 2026-11-28 · § Rebasing and conflict resolution
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:192-193 · docs copy, copied 2026-11-28 · § Known limitations
- also: palantir/docs/foundry/logic/branching-logic.md:82-84 · docs copy, copied 2026-11-28 · § Rebasing and conflict resolution
- also: palantir/docs/foundry/ontologies/branching-ontology.md:114-114 · docs copy, copied 2026-11-28 · § Resolve merge conflicts

## `toolchain-action.branch-scope`: What does a change on a branch affect on main, and are edits made by actions on a branch ever merged?

- decides: palantir/docs/foundry/action-types/branching-action-types.md:11-11 · docs copy, copied 2026-11-28 · § Branching action types
- decides: palantir/docs/foundry/action-types/branching-action-types.md:33-35 · docs copy, copied 2026-11-28 · § Prerequisites
- decides: palantir/docs/foundry/action-types/branching-action-types.md:39-39 · docs copy, copied 2026-11-28 · § Working with function-backed actions on a branch
- decides: palantir/docs/foundry/action-types/branching-action-types.md:104-108 · docs copy, copied 2026-11-28 · § Known limitations
- decides: palantir/docs/foundry/announcements/2026-11.md:507-513 · docs copy, copied 2026-12-05 · § Test media upload workflows on global branches
- decides: palantir/docs/foundry/global-branching/branch-security.md:78-80 · docs copy, copied 2026-11-28 · § Ontology
- decides: palantir/docs/foundry/global-branching/core-concepts.md:45-45 · docs copy, copied 2026-12-05 · § Editing resources
- decides: palantir/docs/foundry/global-branching/core-concepts.md:57-65 · docs copy, copied 2026-12-05 · § Removing changes from your branch
- decides: palantir/docs/foundry/global-branching/overview.md:19-19 · docs copy, copied 2026-11-28 · § Example Global Branching workflow
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:80-82 · docs copy, copied 2026-11-28 · § Media sets referenced by object types
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:194-194 · docs copy, copied 2026-11-28 · § Known limitations
- also: palantir/docs/foundry/agents/overview.md:32-32 · docs copy, copied 2026-11-19 · § Key capabilities
- also: palantir/docs/foundry/automate/overview.md:54-54 · docs copy, copied 2026-11-20 · § Automate
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:104-104 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/global-branching/core-concepts.md:11-17 · docs copy, copied 2026-12-05 · § Branching
- also: palantir/docs/foundry/global-branching/core-concepts.md:51-53 · docs copy, copied 2026-12-05 · § Updates from the `main` branch
- also: palantir/docs/foundry/global-branching/integrations.md:38-40 · docs copy, copied 2026-11-28 · § Notable limitations
- also: palantir/docs/foundry/global-branching/overview.md:11-13 · docs copy, copied 2026-11-28 · § Global Branching
- also: palantir/docs/foundry/global-branching/overview.md:21-21 · docs copy, copied 2026-11-28 · § Example Global Branching workflow
- also: palantir/docs/foundry/ontologies/branching-ontology.md:33-35 · docs copy, copied 2026-11-28 · § Adding and modifying resources
- also: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:11-13 · docs copy, copied 2026-11-28 · § Ontology proposals \[Legacy]
- also: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:47-47 · docs copy, copied 2026-11-28 · § 1. Create your branch
- also: palantir/docs/foundry/release-notes/2026.md:9219-9219 · docs copy, copied 2026-12-05 · § Bulk edits on a global branch
- said (latest): palantir/talks/devcon6/devcon6-19-U_KHJ5x5-8M.md:39-39 · talk transcript, devcon6 · § [00:00-00:25] Global branching in Workflow Lineage · confirmed by palantir/docs/foundry/release-notes/2026.md

## `toolchain-action.deploy-as-code`: How is an Ontology defined as code deployed from its repository to several environments?

- decides: palantir/docs/foundry/superrepo/advanced-workflows.md:54-63 · docs copy, copied 2026-12-05 · § Bundle a multi-product SuperRepo
- decides: palantir/docs/foundry/superrepo/prepare-first-deploy.md:23-29 · docs copy, copied 2026-12-05 · § Step 1: Configure your deployment
- decides: palantir/docs/foundry/superrepo/prepare-first-deploy.md:61-67 · docs copy, copied 2026-12-05 · § Deploy from outside the Palantir platform
- also: palantir/docs/foundry/superrepo/advanced-workflows.md:17-52 · docs copy, copied 2026-12-05 · § Add multiple products
- also: palantir/docs/foundry/superrepo/core-concepts.md:85-85 · docs copy · § Continuous integration
- also: palantir/docs/foundry/superrepo/core-concepts.md:93-95 · docs copy · § Marketplace
- also: palantir/docs/foundry/superrepo/faq.md:29-31 · docs copy, copied 2026-11-28 · § Can I publish my SuperRepo from GitHub Actions or CircleCI?
- also: palantir/docs/foundry/superrepo/faq.md:33-35 · docs copy, copied 2026-11-28 · § How does SuperRepo use Marketplace?
- also: palantir/docs/foundry/superrepo/prepare-first-deploy.md:15-17 · docs copy, copied 2026-12-05 · § Prepare for your first deployment
- also: palantir/docs/foundry/superrepo/prepare-first-deploy.md:43-51 · docs copy, copied 2026-12-05 · § Deploy from the Palantir platform
- also: palantir/docs/foundry/superrepo/prepare-first-deploy.md:74-77 · docs copy, copied 2026-12-05 · § Step 3: Verify your installation
- said (latest): palantir/talks/devcon6/devcon6-08-elzenOIEdtI.md:76-78 · talk transcript, devcon6 · § [05:55-08:04] The developer loop: local embedded Ontology, hosting and deployment · confirmed by palantir/docs/foundry/superrepo/core-concepts.md

## `toolchain-action.deployed-function-release`: How is a new version of a deployed function released to the applications that use it with little downtime?

- decides: palantir/docs/foundry/functions/python-functions-workshop.md:25-33 · docs copy, copied 2026-12-05 · § Cut a new release

## `toolchain-action.function-portability`: How does a function stay portable across environments: which of its references should be aliases rather than hard-coded values?

- decides: palantir/docs/foundry/functions/custom-aliases.md:11-11 · docs copy, copied 2026-11-28 · § Custom aliases
- decides: palantir/docs/foundry/functions/custom-aliases.md:19-19 · docs copy, copied 2026-11-28 · § Define a custom alias
- decides: palantir/docs/foundry/functions/custom-aliases.md:52-52 · docs copy, copied 2026-11-28 · § Use custom aliases with Marketplace
- decides: palantir/docs/foundry/functions/custom-aliases.md:70-70 · docs copy, copied 2026-11-28 · § Installation experience
- decides: palantir/docs/foundry/functions/language-models-python-tsv2.md:30-32 · docs copy, copied 2026-11-28 · § Import a language model
- decides: palantir/docs/foundry/functions/marketplace-functions.md:170-180 · docs copy, copied 2026-11-28 · § Custom aliases
- decides: palantir/docs/foundry/functions/marketplace-functions.md:182-190 · docs copy, copied 2026-11-28 · § Model aliases
- decides: palantir/docs/foundry/functions/model-aliases.md:9-25 · docs copy, copied 2026-11-28 · § Model aliases
- decides: palantir/docs/foundry/functions/source-aliases.md:9-11 · docs copy, copied 2026-11-28 · § Source aliases
- decides: palantir/docs/foundry/functions/source-aliases.md:95-109 · docs copy, copied 2026-11-28 · § Use source aliases with Marketplace
- also: palantir/docs/foundry/functions/language-models-python-tsv2.md:68-68 · docs copy, copied 2026-11-28 · § Write a function that uses a language model
- also: palantir/docs/foundry/functions/model-aliases.md:47-53 · docs copy, copied 2026-11-28 · § Use a model alias in code
- also: palantir/docs/foundry/functions/source-aliases.md:33-35 · docs copy, copied 2026-11-28 · § Add a source alias

## `toolchain-action.function-publish`: What does tagging a version of a functions repository publish, and from which branch and checks?

- decides: palantir/docs/foundry/functions/navigating-vscode.md:69-81 · docs copy, copied 2026-11-28 · § Commit, propose, and tag changes
- decides: palantir/docs/foundry/functions/python-functions-local-development.md:23-26 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/functions/typescript-v1-getting-started.md:57-63 · docs copy, copied 2026-11-28 · § Publish a function
- decides: palantir/docs/foundry/functions/typescript-v2-getting-started.md:48-58 · docs copy, copied 2026-12-05 · § Test in live preview
- also: palantir/docs/foundry/functions/python-getting-started.md:52-69 · docs copy, copied 2026-11-28 · § Commit and publish a function
- also: palantir/docs/foundry/functions/typescript-v1-getting-started.md:69-71 · docs copy, copied 2026-11-28 · § Publish a function
- also: palantir/docs/foundry/palantir-mcp/available-tools.md:137-137 · docs copy, copied 2026-11-28 · § Code Repository tools

## `toolchain-action.function-repository`: How should functions be grouped into repositories, and what do the functions of one repository share?

- decides: palantir/docs/foundry/functions/python-getting-started.md:13-15 · docs copy, copied 2026-11-28 · § Create a Python functions repository
- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:43-43 · docs copy, copied 2026-11-28 · § Declare a function
- also: palantir/docs/foundry/functions/navigating-vscode.md:77-79 · docs copy, copied 2026-11-28 · § Commit, propose, and tag changes
- also: palantir/docs/foundry/functions/python-functions-workshop.md:27-27 · docs copy, copied 2026-12-05 · § Cut a new release
- also: palantir/docs/foundry/ontology-manager/overview.md:118-118 · docs copy, copied 2026-11-28 · § Navigate to the Functions Code Repository
- also: palantir/docs/foundry/ontology-manager/save-changes.md:39-39 · docs copy, copied 2026-11-28 · § Handle errors and warnings

## `toolchain-action.function-version-range`: Should a consumer depend on a pinned function version or a version range, and which version does a range resolve to at run time?

- decides: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:9-13 · docs copy, copied 2026-11-28 · § Version range dependencies for functions
- decides: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:19-25 · docs copy, copied 2026-11-28 · § Version ranges
- decides: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:27-33 · docs copy, copied 2026-11-28 · § Version range resolution
- decides: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:35-45 · docs copy, copied 2026-11-28 · § Risks

## `toolchain-action.function-versioning`: How must a function's versions be chosen: which changes break its consumers, and what do the compatibility checks miss?

- decides: palantir/docs/foundry/functions/functions-versioning.md:11-11 · docs copy, copied 2026-11-28 · § Function versioning
- decides: palantir/docs/foundry/functions/functions-versioning.md:15-15 · docs copy, copied 2026-11-28 · § Backward compatible changes vs. breaking changes
- decides: palantir/docs/foundry/functions/functions-versioning.md:23-29 · docs copy, copied 2026-11-28 · § Backward compatible changes vs. breaking changes
- decides: palantir/docs/foundry/functions/functions-versioning.md:45-49 · docs copy, copied 2026-11-28 · § Choosing a release version
- decides: palantir/docs/foundry/functions/functions-versioning.md:53-60 · docs copy, copied 2026-11-28 · § Backward compatibility checks
- decides: palantir/docs/foundry/functions/functions-versioning.md:62-62 · docs copy, copied 2026-11-28 · § Backward compatibility checks
- decides: palantir/docs/foundry/functions/functions-versioning.md:64-66 · docs copy, copied 2026-11-28 · § Backward compatibility checks
- decides: palantir/docs/foundry/functions/functions-versioning.md:74-76 · docs copy, copied 2026-11-28 · § Caveat: Custom types
- decides: palantir/docs/foundry/functions/functions-versioning.md:80-80 · docs copy, copied 2026-11-28 · § Restrict stable version tags
- decides: palantir/docs/foundry/functions/functions-versioning.md:88-88 · docs copy, copied 2026-11-28 · § Choosing release versions in the 0.y.z initial development phase
- decides: palantir/docs/foundry/functions/functions-versioning.md:92-92 · docs copy, copied 2026-11-28 · § Accidentally releasing a backward incompatible change as a patch or minor version
- decides: palantir/docs/foundry/functions/marketplace-functions.md:54-56 · docs copy, copied 2026-11-28 · § Deduplication mode
- decides: palantir/docs/foundry/functions/query-functions.md:108-117 · docs copy, copied 2026-11-28 · § Version and update API-named queries
- decides: palantir/docs/foundry/functions/webhooks.md:233-245 · docs copy, copied 2026-11-28 · § Handle version changes in functions and webhooks
- also: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:37-37 · docs copy, copied 2026-11-28 · § Risks

## `toolchain-action.installed-function-version`: Which version and API name does a function installed from a product get, and what happens when they are already taken?

- decides: palantir/docs/foundry/functions/marketplace-functions.md:45-63 · docs copy, copied 2026-11-28 · § Deduplication mode
- decides: palantir/docs/foundry/functions/marketplace-functions.md:65-87 · docs copy, copied 2026-11-28 · § Stable mode

## `toolchain-action.manual-change`: What must be done before a managed deployment is changed by hand?

- decides: palantir/docs/apollo/core/plans-and-constraints.md:178-179 · docs copy · § Suppression window constraint
- decides: palantir/docs/foundry/superrepo/faq.md:21-23 · docs copy, copied 2026-11-28 · § Can I edit an object type in Ontology Manager if I created it in a SuperRepo?

## `toolchain-action.ontology-migration`: Can an Ontology's resources move to another Ontology, and what do they keep or lose there: permissions, edits, value types?

- decides: palantir/docs/foundry/ontologies/ontology-migration.md:9-11 · docs copy, copied 2026-11-28 · § Migrate ontological resources to another ontology
- decides: palantir/docs/foundry/ontologies/ontology-migration.md:11-11 · docs copy, copied 2026-11-28 · § Migrate ontological resources to another ontology
- decides: palantir/docs/foundry/ontologies/ontology-migration.md:24-26 · docs copy, copied 2026-11-28 · § Supported resources and limitations
- decides: palantir/docs/foundry/ontologies/ontology-migration.md:28-28 · docs copy, copied 2026-11-28 · § Supported resources and limitations
- decides: palantir/docs/foundry/ontologies/ontology-migration.md:34-34 · docs copy, copied 2026-11-28 · § Before you begin

## `toolchain-action.package-actions`: Can an action type be packaged into a product for another Ontology, and what must its submission criteria avoid?

- decides: palantir/docs/foundry/action-types/marketplace-action-types.md:11-15 · docs copy, copied 2026-11-28 · § Add action types to Marketplace product
- decides: palantir/docs/foundry/action-types/marketplace-action-types.md:15-15 · docs copy, copied 2026-11-28 · § Supported features
- decides: palantir/docs/foundry/action-types/marketplace-action-types.md:27-27 · docs copy, copied 2026-11-28 · § Adding action types to products

## `toolchain-action.package-functions`: How is a function packaged into a product for another environment: its source, execution mode, inputs and aliases, and what fails on install?

- decides: palantir/docs/foundry/functions/marketplace-functions.md:29-33 · docs copy, copied 2026-11-28 · § Including source code for code repositories
- decides: palantir/docs/foundry/functions/marketplace-functions.md:89-111 · docs copy, copied 2026-11-28 · § Deployed functions
- decides: palantir/docs/foundry/functions/marketplace-functions.md:121-130 · docs copy, copied 2026-11-28 · § Only one version of a function can be deployed at a time
- decides: palantir/docs/foundry/functions/marketplace-functions.md:136-168 · docs copy, copied 2026-11-28 · § Static function inputs
- decides: palantir/docs/foundry/functions/marketplace-functions.md:194-200 · docs copy, copied 2026-11-28 · § Interface inputs in Marketplace functions
- also: palantir/docs/foundry/functions/python-ontology-edits.md:147-147 · docs copy, copied 2026-11-28 · § Declare edited link types

## `toolchain-action.package-types`: Which object types, link types and properties can be packaged into a product for another Ontology to install, and what stays out?

- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:124-134 · docs copy, copied 2026-12-05 · § Marketplace usage
- decides: palantir/docs/foundry/object-link-types/marketplace-ontology-types.md:15-19 · docs copy, copied 2026-11-28 · § Unsupported features
- decides: palantir/docs/foundry/object-link-types/marketplace-ontology-types.md:21-23 · docs copy, copied 2026-11-28 · § Unsupported features
- decides: palantir/docs/foundry/object-link-types/marketplace-ontology-types.md:43-43 · docs copy, copied 2026-11-28 · § Add link types to products
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:59-63 · docs copy, copied 2026-11-28 · § Packaging and installing with different permission models
- also: palantir/docs/foundry/object-permissioning/ontology-permissions.md:78-82 · docs copy, copied 2026-11-28 · § Marketplace and file classifications

## `toolchain-action.platform-agent-branch`: What does an agent that edits the Ontology's types need, and should it work on a branch?

- decides: palantir/docs/foundry/ai-fde/overview.md:17-17 · docs copy, copied 2026-12-05 · § Requirements
- decides: palantir/docs/foundry/palantir-mcp/example-mcp-workflows.md:101-105 · docs copy, copied 2026-11-28 · § Ontology modification and SDK generation
- decides: palantir/docs/foundry/palantir-mcp/security.md:79-79 · docs copy, copied 2026-11-28 · § Write access
- also: palantir/docs/foundry/architecture-center/aip-architecture.md:35-35 · docs copy, copied 2026-11-20 · § AIP architecture
- also: palantir/docs/foundry/palantir-mcp/available-tools.md:96-99 · docs copy, copied 2026-11-28 · § Ontology tools

## `toolchain-action.property-type-change`: When a property's base type changes, what else must change: its backing column, the actions that edit it, the index?

- decides: palantir/docs/foundry/action-types/actions-on-structs.md:27-27 · docs copy, copied 2026-11-28 · § Defining actions on struct properties
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:69-93 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:30-30 · docs copy, copied 2026-12-05 · § Property type restrictions
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:155-159 · docs copy, copied 2026-11-28 · § Error: `FieldTypeIncompatibleWithOntologyPropertyType`
- decides: palantir/docs/foundry/object-link-types/edit-properties.md:47-49 · docs copy, copied 2026-11-28 · § Edit a property type’s metadata
- decides: palantir/docs/foundry/object-link-types/edit-properties.md:51-53 · docs copy, copied 2026-11-28 · § Edit a property type’s metadata

## `toolchain-action.proposal-merge`: Who may propose a branch's merge, what must pass before it, and what blocks it?

- decides: palantir/docs/foundry/global-branching/branch-security.md:44-48 · docs copy, copied 2026-11-28 · § Merge permissions
- decides: palantir/docs/foundry/global-branching/branch-security.md:54-54 · docs copy, copied 2026-11-28 · § Merge permissions
- decides: palantir/docs/foundry/global-branching/branch-security.md:60-62 · docs copy, copied 2026-11-28 · § Do not merge setting
- decides: palantir/docs/foundry/global-branching/core-concepts.md:67-81 · docs copy, copied 2026-12-05 · § Create and prepare a proposal
- decides: palantir/docs/foundry/global-branching/core-concepts.md:83-91 · docs copy, copied 2026-12-05 · § Rebasing and conflict resolution
- decides: palantir/docs/foundry/global-branching/core-concepts.md:95-103 · docs copy, copied 2026-12-05 · § Dependency cycles
- decides: palantir/docs/foundry/global-branching/core-concepts.md:108-118 · docs copy, copied 2026-12-05 · § Approval policies
- decides: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:17-17 · docs copy, copied 2026-11-28 · § Resource protection
- decides: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:32-36 · docs copy, copied 2026-11-28 · § Project approval policies
- decides: palantir/docs/foundry/logic/branching-logic.md:49-56 · docs copy, copied 2026-11-28 · § Deployability checks
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:152-152 · docs copy, copied 2026-11-28 · § Prepare your branch for review
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:162-162 · docs copy, copied 2026-11-28 · § Request a review
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:172-174 · docs copy, copied 2026-11-28 · § Review the proposal
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:184-184 · docs copy, copied 2026-11-28 · § Merge your branch
- decides: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:83-85 · docs copy, copied 2026-11-28 · § 4. Review the proposal
- decides: palantir/docs/foundry/ontologies/review-ontology-proposals.md:75-75 · docs copy, copied 2026-11-28 · § Proposal permissions
- also: palantir/docs/foundry/global-branching/application.md:19-19 · docs copy, copied 2026-11-28 · § Homepage
- also: palantir/docs/foundry/global-branching/application.md:82-89 · docs copy, copied 2026-11-28 · § Proposal page
- also: palantir/docs/foundry/global-branching/application.md:93-93 · docs copy, copied 2026-11-28 · § Proposal page
- also: palantir/docs/foundry/global-branching/branch-taskbar.md:35-37 · docs copy, copied 2026-11-28 · § Create proposals and merge changes
- also: palantir/docs/foundry/global-branching/core-concepts.md:123-139 · docs copy, copied 2026-12-05 · § Merge a proposal
- also: palantir/docs/foundry/global-branching/core-concepts.md:185-191 · docs copy, copied 2026-12-05 · § Proposal lifecycle
- also: palantir/docs/foundry/global-branching/overview.md:23-23 · docs copy, copied 2026-11-28 · § Example Global Branching workflow
- also: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:38-40 · docs copy, copied 2026-11-28 · § Default approval policies
- also: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:42-50 · docs copy, copied 2026-11-28 · § Custom approval policy
- also: palantir/docs/foundry/ontologies/branching-ontology.md:180-180 · docs copy, copied 2026-11-28 · § Review the proposal
- also: palantir/docs/foundry/ontologies/branching-ontology.md:196-196 · docs copy, copied 2026-11-28 · § Known limitations
- also: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:77-81 · docs copy, copied 2026-11-28 · § 4. Review the proposal
- also: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:89-89 · docs copy, copied 2026-11-28 · § 5. Release the proposal
- also: palantir/docs/foundry/ontologies/ontology-branches-legacy.md:97-97 · docs copy, copied 2026-11-28 · § 5. Release the proposal
- also: palantir/docs/foundry/ontologies/review-ontology-proposals.md:11-11 · docs copy, copied 2026-11-28 · § Review ontology proposals
- also: palantir/docs/foundry/ontologies/review-ontology-proposals.md:73-73 · docs copy, copied 2026-11-28 · § Proposal permissions
- also: palantir/docs/foundry/ontologies/review-ontology-proposals.md:76-76 · docs copy, copied 2026-11-28 · § Proposal permissions
- said (latest): palantir/talks/devcon6/devcon6-15-Czuw6QT16ws.md:46-46 · talk transcript, devcon6 · § [00:47-01:11] Branching and rebasing UX · confirmed by palantir/docs/foundry/global-branching/core-concepts.md

## `toolchain-action.release-dependencies`: How does a release reach an environment, and how are version dependencies and constraints between products enforced?

- decides: palantir/docs/apollo/core/plans-and-constraints.md:142-162 · docs copy · § Product dependencies constraint
- also: palantir/docs/apollo/core/plans-and-constraints.md:18-18 · docs copy · § Plans
- also: palantir/docs/apollo/core/plans-and-constraints.md:83-86 · docs copy · § Plan failures, suppressions, and rollbacks
- also: palantir/docs/apollo/core/plans-and-constraints.md:115-119 · docs copy · § Constraints

## `toolchain-action.resource-protection`: Which Ontology resources can be protected so that every change needs a branch and an approved proposal, and what must they be first?

- decides: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:11-15 · docs copy, copied 2026-11-28 · § Resource protection and project approval policies
- decides: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:21-21 · docs copy, copied 2026-11-28 · § Resource protection
- decides: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:56-66 · docs copy, copied 2026-11-28 · § Moving a resource to a new project
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:29-29 · docs copy, copied 2026-11-28 · § Adding and modifying resources
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:41-52 · docs copy, copied 2026-11-28 · § Resource protection
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:54-54 · docs copy, copied 2026-11-28 · § Resource protection
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:60-60 · docs copy, copied 2026-11-28 · § Resource protection
- decides: palantir/docs/foundry/ontologies/branching-ontology.md:195-195 · docs copy, copied 2026-11-28 · § Known limitations
- also: palantir/docs/foundry/global-branching/resource-protection-and-approval-policies.md:25-30 · docs copy, copied 2026-11-28 · § Branch protection tab
- also: palantir/docs/foundry/logic/branching-logic.md:60-68 · docs copy, copied 2026-11-28 · § Protected main branch

## `toolchain-action.schema-change-edits`: Which schema changes to an object type or link type erase the history of users' edits, and which are safe?

- decides: palantir/docs/foundry/object-databases/object-storage-v1.md:32-32 · docs copy, copied 2026-11-28 · § Registration
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:13-13 · docs copy, copied 2026-11-28 · § Changing object type schema
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:15-15 · docs copy, copied 2026-11-28 · § Changing object type schema
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:17-17 · docs copy, copied 2026-11-28 · § Changing object type schema
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:21-25 · docs copy, copied 2026-11-28 · § Example workflow
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:35-43 · docs copy, copied 2026-11-28 · § List of breaking schema changes
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:47-51 · docs copy, copied 2026-11-28 · § List of non-breaking schema changes
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:57-59 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:61-61 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:69-115 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:117-117 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:119-120 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:124-127 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:126-126 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:40-46 · docs copy, copied 2026-11-28 · § Link type with writeback
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:41-43 · docs copy, copied 2026-11-28 · § Object type with writeback
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:45-52 · docs copy, copied 2026-11-28 · § Object type with writeback
- decides: palantir/docs/foundry/ontology-manager/save-changes.md:65-65 · docs copy, copied 2026-11-28 · § Respond to a warning message
- also: palantir/docs/foundry/object-edits/schema-migrations.md:63-67 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- also: palantir/docs/foundry/object-edits/schema-migrations.md:129-129 · docs copy, copied 2026-11-28 · § List of supported schema migrations in OSv2
- also: palantir/docs/foundry/object-link-types/edit-object-type.md:135-145 · docs copy, copied 2026-11-28 · § Error: `Phonograph2:InvalidColumnRemoval`

## `toolchain-action.schema-change-reindex`: What happens to live objects when an object type's schema changes?

- decides: palantir/docs/foundry/object-databases/object-storage-v1.md:36-36 · docs copy, copied 2026-11-28 · § Index status
- decides: palantir/docs/foundry/object-edits/schema-migrations.md:31-31 · docs copy, copied 2026-11-28 · § Example workflow
- decides: palantir/docs/foundry/object-indexing/funnel-batch-pipelines.md:65-69 · docs copy · § Replacement pipelines
- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:19-32 · docs copy, copied 2026-11-28 · § Link type without writeback
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:21-33 · docs copy, copied 2026-11-28 · § Object type without writeback
- decides: palantir/docs/foundry/object-link-types/edit-properties.md:61-61 · docs copy, copied 2026-11-28 · § Edit a property type’s metadata
- decides: palantir/docs/foundry/object-link-types/edit-struct-type.md:21-23 · docs copy, copied 2026-11-28 · § Edit a struct property type

## `toolchain-action.schema-save`: How does a change to the Ontology's schema take effect, and how are another user's concurrent changes, warnings and restores handled?

- decides: palantir/docs/foundry/ontology-manager/restore-changes.md:53-55 · docs copy, copied 2026-11-28 · § Restore changes made to a single object type
- decides: palantir/docs/foundry/ontology-manager/save-changes.md:13-13 · docs copy, copied 2026-11-28 · § Save your changes
- decides: palantir/docs/foundry/ontology-manager/save-changes.md:31-31 · docs copy, copied 2026-11-28 · § Handle errors and warnings
- decides: palantir/docs/foundry/ontology-manager/save-changes.md:43-47 · docs copy, copied 2026-11-28 · § Handle updates and merge conflicts
- also: palantir/docs/foundry/ontology-manager/restore-changes.md:21-21 · docs copy, copied 2026-11-28 · § Review changes made to the Ontology globally

## `toolchain-action.staged-writes-version`: Does switching a function to staged writes publish a new major version, and how are its automations moved?

- decides: palantir/docs/foundry/logic/aip-logic-integration-automate.md:87-97 · docs copy, copied 2026-11-20 · § What happens when staged writes are enabled on a Logic function used in an existing automation?
- decides: palantir/docs/foundry/logic/staged-writes.md:68-73 · docs copy, copied 2026-11-20 · § Versioning when switching modes
- decides: palantir/docs/foundry/logic/staged-writes.md:105-116 · docs copy, copied 2026-11-20 · § Create an automation
