---
title: "Spec Kit releases (v1.4.3 down to v1.2.5)"
source_url: "https://github.com/github/spec-kit/releases"
publisher: "GitHub (github/spec-kit repository, Releases page)"
date_published: "v1.4.3 released 19 Nov (2026) per the page; the page shows day and month only"
date_copied: "2026-11-20"
note: "The release entries of the first page of the Releases list, in page order: per release the name, release time, tag, commit and the 'What's Changed' list, as published. Removed: GitHub site navigation and sign-in blocks, the 'Compare' tag chooser, error placeholders ('Uh oh!', 'Sorry, something went wrong'), the avatar line, the Install snippet (the same line in every release), 'Assets' counts and reaction widgets. The labels 'Released ... (the page shows no year).', 'Tag:' and 'Commit:' were added to keep each release's metadata beside its notes. Fetched with Scrapling extract get --ai-targeted."
---

# Spec Kit releases (v1.4.3 down to v1.2.5)

## Spec Kit - 1.4.3

Released 19 Nov 14:31 (the page shows no year).

Tag: [v1.4.3](/github/spec-kit/tree/v1.4.3)

Commit: [`980b3d0`](/github/spec-kit/commit/980b3d027f4bd7958c35f97f618d854b41320e3f)

What's Changed

* chore: bump version to 1.4.3
* fix(extensions): report missing command files on install ([#5479](https://github.com/github/spec-kit/pull/5479))
* test(integrations): make unknown integration checks independent of network ([#5486](https://github.com/github/spec-kit/pull/5486))
* fix(git): handle non-ASCII branches over legacy pipes in create\_new\_feature\_branch.py ([#5475](https://github.com/github/spec-kit/pull/5475))
* feat(extensions): copy declared resources into extension skills ([#5383](https://github.com/github/spec-kit/pull/5383))
* fix(integrations): keep shared scripts executable when the default integration changes ([#5425](https://github.com/github/spec-kit/pull/5425))
* fix(workflows): decode gh api output as UTF-8 in github step ([#5477](https://github.com/github/spec-kit/pull/5477))
* docs: sync Korean README with the current English README ([#5473](https://github.com/github/spec-kit/pull/5473))
* fix: preserve option-like feature descriptions ([#5096](https://github.com/github/spec-kit/issues/5096)) ([#5124](https://github.com/github/spec-kit/pull/5124))
* Update DocGuard — CDD Enforcement to v0.49.0 ([#5472](https://github.com/github/spec-kit/pull/5472))
* [extension] Add Spec Kit for GitHub Projects - human-gated lifecycle extension to community catalog ([#5463](https://github.com/github/spec-kit/pull/5463))
* fix(extensions): write -Json output of extension PowerShell helpers as ASCII ([#5466](https://github.com/github/spec-kit/pull/5466))
* fix(extensions): read git extension inputs as UTF-8 on Windows PowerShell 5.1 ([#5390](https://github.com/github/spec-kit/pull/5390))
* fix(integrations): roll back a built-in upgrade or init that fails before its manifest commit ([#5402](https://github.com/github/spec-kit/pull/5402))
* fix(agents): apply argument-hint and skill post-processing in render\_skill\_command ([#5449](https://github.com/github/spec-kit/pull/5449))
* feat(presets): add bounded Markdown section replacement ([#5462](https://github.com/github/spec-kit/pull/5462))
* [Copilot Dreaming] Prevent metadata-only download checks and unwarranted test demands ([#5455](https://github.com/github/spec-kit/pull/5455))
* feat(docs): host searchable community preset directory ([#5461](https://github.com/github/spec-kit/pull/5461))
* Add jira-lifecycle to community workflow catalog ([#5434](https://github.com/github/spec-kit/pull/5434))
* fix(workflows): preserve run artifacts on invalid startup inputs ([#5435](https://github.com/github/spec-kit/pull/5435))
* chore: release 1.4.2, begin 1.4.3.dev0 development ([#5464](https://github.com/github/spec-kit/pull/5464))

## Spec Kit - 1.4.2

Released 17 Nov 18:03 (the page shows no year).

Tag: [v1.4.2](/github/spec-kit/tree/v1.4.2)

Commit: [`1e421b5`](/github/spec-kit/commit/1e421b58805e33507258d917a16e4d2a403e8358)

What's Changed

* chore: bump version to 1.4.2
* fix(extensions): omit config hint when no scaffolding fails ([#5459](https://github.com/github/spec-kit/pull/5459))
* fix(powershell): write -Json output of the PowerShell helpers as ASCII ([#5417](https://github.com/github/spec-kit/pull/5417))
* Add ghp community bundle entry ([#5457](https://github.com/github/spec-kit/pull/5457))
* fix(bundles): honor bundle integration during init ([#5111](https://github.com/github/spec-kit/pull/5111))
* Update ado community bundle to v0.4.0 ([#5454](https://github.com/github/spec-kit/pull/5454))
* Update A·I·DID·IT — Agile Expansion Pack to v0.2.4 ([#5451](https://github.com/github/spec-kit/pull/5451))
* Update Autonomous Run Governance preset to v0.4.12 ([#5446](https://github.com/github/spec-kit/pull/5446))
* feat(tasks): cite canonical field constraints and analyze drift ([#5458](https://github.com/github/spec-kit/pull/5458))
* Update Spec Kit for Azure DevOps — human-gated lifecycle extension to v0.4.0 ([#5453](https://github.com/github/spec-kit/pull/5453))
* Update DocGuard — CDD Enforcement extension to v0.48.0 ([#5450](https://github.com/github/spec-kit/pull/5450))
* Update SpecKit Companion extension to v0.27.0 ([#5447](https://github.com/github/spec-kit/pull/5447))
* feat: add version provenance to generated skills ([#5456](https://github.com/github/spec-kit/pull/5456))
* fix(5076): escape Rich markup in workflow output ([#5112](https://github.com/github/spec-kit/pull/5112))
* Update ado-lifecycle to 0.4.0 ([#5427](https://github.com/github/spec-kit/pull/5427))
* chore: shorten stale lifecycle to 30/30 days ([#5440](https://github.com/github/spec-kit/pull/5440))
* Add Spec Status extension to community catalog ([#5414](https://github.com/github/spec-kit/pull/5414))
* fix: opt-in OpenCode discovery of hidden Spec Kit files ([#5032](https://github.com/github/spec-kit/pull/5032))
* test: pin the suite interpreter on PATH for parity script subprocesses ([#5361](https://github.com/github/spec-kit/pull/5361))
* chore(deps): bump the codeql-action group with 2 updates ([#5420](https://github.com/github/spec-kit/pull/5420))
* chore: release 1.4.1, begin 1.4.2.dev0 development ([#5445](https://github.com/github/spec-kit/pull/5445))

## Spec Kit - 1.4.1

Released 16 Nov 15:50 (the page shows no year).

Tag: [v1.4.1](/github/spec-kit/tree/v1.4.1)

Commit: [`4b570b6`](/github/spec-kit/commit/4b570b6e9758a12d8b10c0def8da6f1bf5f750f1)

What's Changed

* chore: bump version to 1.4.1
* Add Elephant-Goldfish Model extension to community catalog ([#5444](https://github.com/github/spec-kit/pull/5444))
* Add Spec Kit lifecycle for Jira extension to community catalog ([#5438](https://github.com/github/spec-kit/pull/5438))
* [preset] Add OKR Bet Spec Section preset to community catalog ([#5439](https://github.com/github/spec-kit/pull/5439))
* Add Multi-Repo Workspace Orchestration extension to community catalog ([#5436](https://github.com/github/spec-kit/pull/5436))
* fix(powershell): treat bracketed project paths literally in the git extension ([#5404](https://github.com/github/spec-kit/pull/5404))
* fix(powershell): treat bracketed project paths literally in create-new-feature ([#5399](https://github.com/github/spec-kit/pull/5399))
* fix(powershell): treat project and preset template paths literally ([#5396](https://github.com/github/spec-kit/pull/5396))
* docs(extensions): list the converge hook events ([#5328](https://github.com/github/spec-kit/pull/5328))
* [extension] Add OKR Bets extension to community catalog ([#5412](https://github.com/github/spec-kit/pull/5412))
* Update T-Shirt Sizing Gate extension to v0.2.0 ([#5407](https://github.com/github/spec-kit/pull/5407))
* Update Intake Sequencing Governance preset to v0.2.13 ([#5406](https://github.com/github/spec-kit/pull/5406))
* fix(workflows): expose bundled review verdict inputs ([#5392](https://github.com/github/spec-kit/pull/5392))
* Update Intake Review Governance preset to v0.2.8 ([#5388](https://github.com/github/spec-kit/pull/5388))
* fix(integrations): honor shared refresh for installed targets ([#5377](https://github.com/github/spec-kit/pull/5377))
* Update ado-lifecycle to 0.3.2 ([#5345](https://github.com/github/spec-kit/pull/5345))
* Use handle-based deletion in FileHelper ([#5352](https://github.com/github/spec-kit/pull/5352))
* [extension] Add A·I·DID·IT — Agile Expansion Pack extension to community catalog ([#5375](https://github.com/github/spec-kit/pull/5375))
* Update DocGuard — CDD Enforcement to v0.47.0 ([#5374](https://github.com/github/spec-kit/pull/5374))
* Update Intake Authoring Governance preset to v0.3.12 ([#5372](https://github.com/github/spec-kit/pull/5372))
* chore: release 1.4.0, begin 1.4.1.dev0 development ([#5371](https://github.com/github/spec-kit/pull/5371))

## Spec Kit - 1.4.0

Released 10 Nov 21:26 (the page shows no year).

Tag: [v1.4.0](/github/spec-kit/tree/v1.4.0)

Commit: [`0019fa1`](/github/spec-kit/commit/0019fa14d12f45edabc2cc3176c9168a68bd0f97)

What's Changed

* chore: bump version to 1.4.0
* Use handle-based reads in FileHelper ([#5351](https://github.com/github/spec-kit/pull/5351))
* chore: limit automatic Python 3.11 tests to Linux ([#5367](https://github.com/github/spec-kit/pull/5367))
* Harden initial URL validation in HTTP helpers ([#5350](https://github.com/github/spec-kit/pull/5350))
* Update SpecKit Companion extension to v0.26.0 ([#5365](https://github.com/github/spec-kit/pull/5365))
* Use handle-based text overwrites in FileHelper ([#5353](https://github.com/github/spec-kit/pull/5353))
* Require HTTPS consistently for catalog sources ([#5355](https://github.com/github/spec-kit/pull/5355))
* feat(workflows): workflow functions - project-installed custom pipe filters ([#5303](https://github.com/github/spec-kit/pull/5303))
* feat(integrations): map reasoning effort and context size for Copilot, Codex, and Claude Code ([#5249](https://github.com/github/spec-kit/pull/5249))
* [bundle] Update Spec Kit for Azure DevOps bundle to v0.3.2 ([#5346](https://github.com/github/spec-kit/pull/5346))
* [extension] Add T-Shirt Sizing Gate extension to community catalog ([#5332](https://github.com/github/spec-kit/pull/5332))
* fix(scripts): treat option-like feature descriptions as text in create-new-feature.sh ([#5245](https://github.com/github/spec-kit/pull/5245))
* fix(self-upgrade): don't offer a .dev0/.post0 build's base tag as the rollback version ([#5358](https://github.com/github/spec-kit/pull/5358))
* fix: preserve existing priority from registry when installing/refreshing bundles ([#5331](https://github.com/github/spec-kit/pull/5331))
* test(workflows): pin numeric equality on captured shell stdout with trailing newline ([#5357](https://github.com/github/spec-kit/pull/5357))
* fix(extensions): show catalog entries missing name, version or description ([#5308](https://github.com/github/spec-kit/pull/5308))
* Use handle-based exclusive creation in FileHelper ([#5354](https://github.com/github/spec-kit/pull/5354))
* Validate release tags before running release steps ([#5356](https://github.com/github/spec-kit/pull/5356))
* feat(omp): support integration args and options in build\_exec\_args ([#4876](https://github.com/github/spec-kit/pull/4876))
* Add Spec Kit for Azure DevOps — human-gated lifecycle extension to community catalog ([#5348](https://github.com/github/spec-kit/pull/5348))
* chore: release 1.3.3, begin 1.3.4.dev0 development ([#5349](https://github.com/github/spec-kit/pull/5349))

## Spec Kit - 1.3.3

Released 09 Nov 20:40 (the page shows no year).

Tag: [v1.3.3](/github/spec-kit/tree/v1.3.3)

Commit: [`79cb423`](/github/spec-kit/commit/79cb423c37bb9394bab7a66063c27dfa80b72fba)

What's Changed

* chore: bump version to 1.3.3
* test: make script help assertion resilient to wrapping ([#5347](https://github.com/github/spec-kit/pull/5347))
* Add Spec Kit for Azure DevOps bundle to community catalog ([#5335](https://github.com/github/spec-kit/pull/5335))
* fix(workflows): reject non-standard JSON in shell output ([#5330](https://github.com/github/spec-kit/pull/5330))
* fix(presets): keep user files when removing preset skills ([#5233](https://github.com/github/spec-kit/pull/5233))
* Add ado-lifecycle to community workflow catalog ([#5312](https://github.com/github/spec-kit/pull/5312))
* fix(presets): render missing preset IDs as literal text ([#5314](https://github.com/github/spec-kit/pull/5314))
* fix(presets): report catalog fallback order after removal ([#5313](https://github.com/github/spec-kit/pull/5313))
* fix(workflows): coerce numeric strings for == and != like ordering operators ([#5310](https://github.com/github/spec-kit/pull/5310))
* Update Model Routing Governance preset to v0.2.8 ([#5341](https://github.com/github/spec-kit/pull/5341))
* ci: consolidate lint and dependency audit jobs ([#5301](https://github.com/github/spec-kit/pull/5301))
* feat(workflows): add per-step reasoning effort and context size settings ([#5248](https://github.com/github/spec-kit/pull/5248))
* [extension] Update Quality Gates (Enforcement Layer) extension to v0.6.1 ([#5264](https://github.com/github/spec-kit/pull/5264))
* ci: focus default Python matrix on minimum and maintained releases ([#5302](https://github.com/github/spec-kit/pull/5302))
* [extension] Add Sanduq Progress Report extension to community catalog ([#5300](https://github.com/github/spec-kit/pull/5300))
* docs: document shared integration and workflow-step APIs ([#5296](https://github.com/github/spec-kit/pull/5296))
* docs: add constitution-only persistence and separate evolution guidance ([#5299](https://github.com/github/spec-kit/pull/5299))
* fix: use printf instead of echo for feature description to avoid -n/-e/-E option interpretation ([#5247](https://github.com/github/spec-kit/pull/5247))
* Add User Manual extension to community catalog ([#5295](https://github.com/github/spec-kit/pull/5295))
* docs: add Project Room to community friends ([#5298](https://github.com/github/spec-kit/pull/5298))
* chore: release 1.3.2, begin 1.3.3.dev0 development ([#5297](https://github.com/github/spec-kit/pull/5297))

## Spec Kit - 1.3.2

Released 06 Nov 17:24 (the page shows no year).

Tag: [v1.3.2](/github/spec-kit/tree/v1.3.2)

Commit: [`55264c2`](/github/spec-kit/commit/55264c2f2f2d1146f02abc543cb913dcdf1f9342)

What's Changed

* chore: bump version to 1.3.2
* [extension] Add Assure extension to community catalog ([#5293](https://github.com/github/spec-kit/pull/5293))
* Update Sanduq Workflow to v2.3.2 ([#5292](https://github.com/github/spec-kit/pull/5292))
* docs: clarify uvx environment caching ([#5291](https://github.com/github/spec-kit/pull/5291))
* ci: streamline routine Python test matrix ([#5290](https://github.com/github/spec-kit/pull/5290))
* docs: align existing-project examples with Copilot skills ([#5288](https://github.com/github/spec-kit/pull/5288))
* docs: link installation prerequisites to integration directory ([#5287](https://github.com/github/spec-kit/pull/5287))
* chore(deps): bump astral-sh/setup-uv from 10.0.1 to 10.3.3 ([#5280](https://github.com/github/spec-kit/pull/5280))
* community: update Model Routing Governance to v0.2.6 ([#5279](https://github.com/github/spec-kit/pull/5279))
* chore(deps): bump actions/setup-dotnet from 6.0.0 to 6.1.0 ([#5281](https://github.com/github/spec-kit/pull/5281))
* docs: correct offline Windows PowerShell prerequisite ([#5277](https://github.com/github/spec-kit/pull/5277))
* ci: add Python 3.15 to test and audit matrices ([#5278](https://github.com/github/spec-kit/pull/5278))
* docs: standardize local development on a checkout virtualenv ([#5276](https://github.com/github/spec-kit/pull/5276))
* fix(integrations): refresh the fallback's manifest hashes on uninstall ([#5274](https://github.com/github/spec-kit/pull/5274))
* Add deja-vu session recall extension to community catalog ([#5255](https://github.com/github/spec-kit/pull/5255))
* docs: align installation verification with Copilot skills ([#5275](https://github.com/github/spec-kit/pull/5275))
* Add Illustrate extension to community catalog ([#5273](https://github.com/github/spec-kit/pull/5273))
* Add Pull Request Workflow extension to community catalog ([#5268](https://github.com/github/spec-kit/pull/5268))
* Add Sanduq Workflow extension to community catalog ([#5266](https://github.com/github/spec-kit/pull/5266))
* Add GitHub Project Lifecycle Sync extension to community catalog ([#5265](https://github.com/github/spec-kit/pull/5265))
* chore: release 1.3.1, begin 1.3.2.dev0 development ([#5271](https://github.com/github/spec-kit/pull/5271))

## Spec Kit - 1.3.1

Released 05 Nov 16:23 (the page shows no year).

Tag: [v1.3.1](/github/spec-kit/tree/v1.3.1)

Commit: [`51f03cf`](/github/spec-kit/commit/51f03cfccfe20e6744aefbb76c50521fdf306673)

What's Changed

* chore: bump version to 1.3.1
* Update Quality Gates (Enforcement Layer) extension to v0.6.0 ([#5253](https://github.com/github/spec-kit/pull/5253))
* fix(catalogs): name a scheme-less catalog URL instead of reporting "got ://" ([#5251](https://github.com/github/spec-kit/pull/5251))
* fix(extensions): keep git warnings from failing initialize-repo.ps1 on Windows PowerShell 5.1 ([#5252](https://github.com/github/spec-kit/pull/5252))
* fix(workflows): reject non-JSON constants in from\_json ([#5250](https://github.com/github/spec-kit/pull/5250))
* docs: give workflow steps a dedicated category ([#5243](https://github.com/github/spec-kit/pull/5243))
* docs: refresh homepage figures and community examples ([#5242](https://github.com/github/spec-kit/pull/5242))
* Update DocGuard — CDD Enforcement to v0.46.0 ([#5238](https://github.com/github/spec-kit/pull/5238))
* Update Agent Parity Governance preset to v0.4.5 ([#5236](https://github.com/github/spec-kit/pull/5236))
* docs: consolidate overview navigation and source pages ([#5234](https://github.com/github/spec-kit/pull/5234))
* fix(agent-context): skip non-file plan candidates ([#5222](https://github.com/github/spec-kit/pull/5222))
* docs: add October 2026 newsletter ([#5235](https://github.com/github/spec-kit/pull/5235))
* docs: organize usage guides under How to ([#5230](https://github.com/github/spec-kit/pull/5230))
* docs: extend project history through early November 2026 ([#5231](https://github.com/github/spec-kit/pull/5231))
* docs: simplify integrations navigation dropdown ([#5229](https://github.com/github/spec-kit/pull/5229))
* Update Quality Gates (Enforcement Layer) extension to v0.5.1 ([#5228](https://github.com/github/spec-kit/pull/5228))
* docs: consolidate bundle documentation and remove unusable examples ([#5226](https://github.com/github/spec-kit/pull/5226))
* Update Cross-Platform Governance preset to v0.2.5 ([#5218](https://github.com/github/spec-kit/pull/5218))
* docs: consolidate and correct workflow documentation ([#5225](https://github.com/github/spec-kit/pull/5225))
* fix(cli): don't self-upgrade uv tool installs on Windows ([#5149](https://github.com/github/spec-kit/pull/5149))
* chore: release 1.3.0, begin 1.3.1.dev0 development ([#5224](https://github.com/github/spec-kit/pull/5224))

## Spec Kit - 1.3.0

Released 03 Nov 18:25 (the page shows no year).

Tag: [v1.3.0](/github/spec-kit/tree/v1.3.0)

Commit: [`34a0d38`](/github/spec-kit/commit/34a0d388eac671d656eb05b125ad3ed6056168ed)

What's Changed

* chore: bump version to 1.3.0
* docs: consolidate and correct preset documentation ([#5223](https://github.com/github/spec-kit/pull/5223))
* [bug-fix] Fix oversized-number-crash: bound Python --number parsing ([#5200](https://github.com/github/spec-kit/pull/5200))
* docs: consolidate and correct extension documentation ([#5221](https://github.com/github/spec-kit/pull/5221))
* fix: detect relocated uv and pipx tool installations ([#5103](https://github.com/github/spec-kit/pull/5103))
* chore(ci): test Python 3.11 and 3.12 ([#5220](https://github.com/github/spec-kit/pull/5220))
* fix: invoke registered command hook only once ([#5219](https://github.com/github/spec-kit/pull/5219))
* [Copilot Dreams] Avoid rejecting supported extension submissions ([#5216](https://github.com/github/spec-kit/pull/5216))
* fix(cline): keep .md extension on speckit.\* file names in command bodies ([#5168](https://github.com/github/spec-kit/pull/5168))
* feat(integrations): add process\_registered\_command hook with source\_id ([#5215](https://github.com/github/spec-kit/pull/5215))
* [preset] Update A11Y Governance preset to v0.4.6 ([#5212](https://github.com/github/spec-kit/pull/5212))
* feat!: remove taskstoissues from core ([#5053](https://github.com/github/spec-kit/pull/5053))
* Add Guildwork: request, verdict, register extension to community catalog ([#5214](https://github.com/github/spec-kit/pull/5214))
* fix(extensions): stop the git extension's fetch from waiting on a credential prompt ([#5201](https://github.com/github/spec-kit/pull/5201))
* fix(workflows): decode code-page shell output in Python's UTF-8 mode ([#5209](https://github.com/github/spec-kit/pull/5209))
* feat(workflows): parse workflow expressions with a Lark LALR grammar ([#5171](https://github.com/github/spec-kit/pull/5171))
* feat(copilot): add --no-model-invocation integration option ([#5118](https://github.com/github/spec-kit/pull/5118))
* fix: preserve Windows drive paths in bundle catalog config ([#5205](https://github.com/github/spec-kit/pull/5205))
* fix(extensions): skip catalog entries without a version on update ([#5108](https://github.com/github/spec-kit/pull/5108))
* feat(integrations): add a preflight\_setup() hook that runs before shared writes ([#5198](https://github.com/github/spec-kit/pull/5198))
* chore: release 1.2.6, begin 1.2.7.dev0 development ([#5211](https://github.com/github/spec-kit/pull/5211))

## Spec Kit - 1.2.6

Released 02 Nov 14:29 (the page shows no year).

Tag: [v1.2.6](/github/spec-kit/tree/v1.2.6)

Commit: [`9eacc24`](/github/spec-kit/commit/9eacc24ffe47eadf035a3af601e4dabfb15b8fde)

What's Changed

* chore: bump version to 1.2.6
* feat(droid): add --no-model-invocation integration option ([#5116](https://github.com/github/spec-kit/pull/5116))
* fix(extensions): make extension add name optional with --from ([#5197](https://github.com/github/spec-kit/pull/5197))
* fix(extensions): skip non-UTF-8 catalog responses ([#5196](https://github.com/github/spec-kit/pull/5196))
* feat: add `specify workflow definition` for run-scoped definitions ([#4912](https://github.com/github/spec-kit/pull/4912))
* fix(integrations): refresh manifest hashes after init --force and switch rollback ([#5193](https://github.com/github/spec-kit/pull/5193))
* fix(workflows): stop dispatching "None" as command step arguments ([#5016](https://github.com/github/spec-kit/pull/5016))
* feat(workflows): add opt-in strict shell execution ([#5181](https://github.com/github/spec-kit/pull/5181))
* chore(deps): bump DavidAnson/markdownlint-cli2-action ([#5191](https://github.com/github/spec-kit/pull/5191))
* chore(deps): bump the codeql-action group with 2 updates ([#5189](https://github.com/github/spec-kit/pull/5189))
* fix: reject symlinked integration state ([#5176](https://github.com/github/spec-kit/pull/5176))
* fix: reject trailing newlines in extension IDs ([#5186](https://github.com/github/spec-kit/pull/5186))
* fix: reject trailing newlines in preset IDs ([#5188](https://github.com/github/spec-kit/pull/5188))
* fix(templates): start spec.md from the composed spec-template ([#5187](https://github.com/github/spec-kit/pull/5187))
* docs: move extension API reference into documentation ([#5174](https://github.com/github/spec-kit/pull/5174))
* Update iSAQB Architecture Governance preset to v0.2.5 ([#5183](https://github.com/github/spec-kit/pull/5183))
* fix: reject unsafe self-upgrade installer paths ([#5172](https://github.com/github/spec-kit/pull/5172))
* fix(bundles): refuse to build when bundle.yml or README.md is a symlink ([#5169](https://github.com/github/spec-kit/pull/5169))
* docs(assess): clarify README invocation guidance ([#5068](https://github.com/github/spec-kit/pull/5068))
* fix(integrations): refresh manifest hashes after preset registration on switch and use ([#5145](https://github.com/github/spec-kit/pull/5145))
* chore: release 1.2.5, begin 1.2.6.dev0 development ([#5167](https://github.com/github/spec-kit/pull/5167))

## Spec Kit - 1.2.5

Released 28 Oct 19:27 (the page shows no year).

Tag: [v1.2.5](/github/spec-kit/tree/v1.2.5)

Commit: [`4572a67`](/github/spec-kit/commit/4572a67fe0e72a6837e2d7bb0fda875bc41482e5)

What's Changed

* chore: bump version to 1.2.5
* docs: publish extension development guide on docs site ([#5166](https://github.com/github/spec-kit/pull/5166))
* docs: publish extensions overview and navigation ([#5165](https://github.com/github/spec-kit/pull/5165))
* fix(extensions): load top-level defaults from extension.yml ([#5164](https://github.com/github/spec-kit/pull/5164))
* fix(bundles): reject integration mappings without an id ([#5161](https://github.com/github/spec-kit/pull/5161))
* docs: publish extension publishing guide on the docs site ([#5163](https://github.com/github/spec-kit/pull/5163))
* feat(workflows): expose installed workflow listing through MCP ([#5115](https://github.com/github/spec-kit/pull/5115))
* fix(extensions): reject hook commands that are not strings ([#5146](https://github.com/github/spec-kit/pull/5146))
* fix(workflows): accept equivalent version spellings in archive updates ([#5155](https://github.com/github/spec-kit/pull/5155))
* Add Domain Spec Maintenance extension to community catalog ([#5162](https://github.com/github/spec-kit/pull/5162))
* Update Architecture Governance preset to v0.6.5 ([#5153](https://github.com/github/spec-kit/pull/5153))
* Update Quality Gates (Enforcement Layer) extension to v0.5.0 ([#5151](https://github.com/github/spec-kit/pull/5151))
* Update SFSpeckit — Salesforce Spec-Driven Development to v2.0.1 ([#5154](https://github.com/github/spec-kit/pull/5154))
* docs(workflows): correct filtered-count comparison guidance ([#5148](https://github.com/github/spec-kit/pull/5148))
* fix: validate collected extension events ([#5133](https://github.com/github/spec-kit/pull/5133))
* test(workflows): pin untested workflow expression behavior ([#5130](https://github.com/github/spec-kit/pull/5130))
* fix(presets): treat non-mapping command frontmatter as empty ([#5125](https://github.com/github/spec-kit/pull/5125))
* fix(workflows): handle undecodable shell output as a step failure ([#5064](https://github.com/github/spec-kit/pull/5064))
* fix(vibe): keep user comments that follow a managed hook block ([#5109](https://github.com/github/spec-kit/pull/5109))
* [extension] Add Shared Knowledge extension to community catalog ([#5140](https://github.com/github/spec-kit/pull/5140))
* chore: release 1.2.4, begin 1.2.5.dev0 development ([#5142](https://github.com/github/spec-kit/pull/5142))
