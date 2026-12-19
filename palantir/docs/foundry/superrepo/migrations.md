---
title: "Documentation | Development > Migrations"
source_url: "https://www.palantir.com/docs/foundry/superrepo/migrations/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# SuperRepo migrations

:::callout{theme="neutral" title="Beta"}
SuperRepo is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

SuperRepo migrations update an existing repository's files and configuration as Foundry tooling evolves. Migrations are included in the [Foundry CLI](/docs/foundry/superrepo/foundry-cli/) and can update build configuration, development tooling, or component files.

A repository upgrade can include both dependency updates and migrations. Dependency updates automatically raise versions for Palantir-managed packages (such as `@osdk/*`, `@foundry/*`, and `@palantir/*` packages) used by your SuperRepo components. Third-party dependencies are not updated automatically and remain yours to maintain. Migrations apply changes to the repository that a dependency update alone cannot make.

## Understand migration versions

The CLI records migration progress in `foundry.yml`:

* The top-level `migrationVersion` tracks migrations for the repository root.
* Each component's `migrationVersion` tracks migrations for that component.

Migration versions are increasing integers, starting at zero. The repository root and each component type have independent version sequences, so their version numbers do not need to match. These numbers track migration progress separately from CLI and dependency versions.

For each target, the CLI applies outstanding migrations in version order and records successful completion. Later upgrades do not repeat completed migrations. If a target has no `migrationVersion`, the CLI considers all migrations for that target outstanding.

A migration may make no changes to your repository files (for example, if your repository does not use the configuration being updated). In that case, the CLI still increments `migrationVersion` to record that no changes were required.

Leave `migrationVersion` values managed by the CLI. Increasing a value manually can cause required migrations to be skipped.

## Preview an upgrade

In local development, run `foundry update self` first to [update the Foundry CLI](/docs/foundry/superrepo/foundry-cli/#update-the-cli) and get the latest available migrations. From your SuperRepo, preview recommended dependency updates and outstanding migrations:

```bash
foundry update repo --list
```

This command displays the upgrade plan without changing repository files.

## Apply an upgrade

In local development, run `foundry update self` first so your CLI includes the latest migrations. Start from a Git repository with a clean working tree by committing or stashing existing changes, then run:

```bash
foundry update repo --apply
```

The CLI applies compatible dependency updates and outstanding migrations without asking for interactive confirmation.

After the upgrade completes, review the resulting changes, run your project's checks, and commit the changes, including any `migrationVersion` updates in `foundry.yml`.

## Continue after manual changes

Some migrations require manual changes. In that case, the CLI prints instructions and preserves completed migration progress. Follow the instructions, then resume the upgrade:

```bash
foundry update repo --continue
```

Unlike `--apply`, which requires a clean Git working tree, `--continue` accepts uncommitted changes in your working tree. This lets you keep completed upgrade changes and your manual edits together in one commit instead of committing a partial upgrade first. After the upgrade completes, review, check, and commit the resulting changes.

## Upgrade pull requests in Foundry

For active SuperRepos hosted in [Code Repositories](/docs/foundry/code-repositories/overview/), Foundry periodically opens [repository upgrade](/docs/foundry/code-repositories/repository-upgrades/) pull requests. Rather than overwriting generated files directly from a template, the `foundry-upgrade` job in `ci.yml` runs `foundry update repo --apply` on the upgrade branch.

This job updates Palantir-managed npm packages, regenerates the lock file, applies outstanding CLI migrations, and commits the resulting changes back to the pull request. You can then review and merge the pull request once CI checks pass.

If a migration requires manual changes, the upgrade job fails and prints instructions in the CI logs. Run the upgrade locally with `foundry update repo --apply`, follow the printed instructions, and finish with `foundry update repo --continue`.

If your Foundry-hosted SuperRepo's `ci.yml` does not yet include the `foundry-upgrade` job, run `foundry update repo` manually once to add it. SuperRepos hosted outside Foundry do not receive automated pull requests and should run `foundry update repo` locally or in their own CI.
