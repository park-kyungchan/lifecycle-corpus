---
title: "Documentation | SuperRepo > FAQ"
source_url: "https://www.palantir.com/docs/foundry/superrepo/faq/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# FAQ

:::callout{theme="neutral" title="Beta"}
SuperRepo is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

The following questions and answers cover common topics about working with SuperRepos.

## Can I migrate existing resources to a SuperRepo?

Existing Ontology entities can be imported into a SuperRepo rather than redefined in code; review [Importing](/docs/foundry/superrepo/core-concepts/#importing) for details. Support for additional component types is expanding over time; review [Coming in the future](/docs/foundry/superrepo/in-development/) for the capabilities currently in development.

## Can I edit an object type in Ontology Manager if I created it in a SuperRepo?

No. By default, SuperRepo installations are locked. If you must edit an installed object type directly, you can [unlock the project](/docs/foundry/marketplace/installations/#unlock-a-project), but edits to an unlocked type are overwritten the next time your SuperRepo is deployed.

## Can I define PySpark transforms in a SuperRepo?

No. SuperRepo does not currently support [PySpark transforms](/docs/foundry/transforms-python/overview/). Data pipeline support is in development; review [Coming in the future](/docs/foundry/superrepo/in-development/) for the capabilities currently planned.

## Can I publish my SuperRepo from GitHub Actions or CircleCI?

Yes. You can use the [Foundry CLI](/docs/foundry/superrepo/foundry-cli/) to deploy your SuperRepo from any CI system of your choice.

## How does SuperRepo use Marketplace?

SuperRepo deploys your repository via [Foundry DevOps](/docs/foundry/foundry-devops/overview/) as a Marketplace product. Both `foundry deploy` and the deployment job that runs when you tag a version upload a new product version and then [install](/docs/foundry/marketplace/installations/) it on your enrollment.

## Can I define compute modules in a SuperRepo?

No. SuperRepo does not currently support [compute modules](/docs/foundry/compute-modules/overview/).

## How do I back my object type with a stream?

Object types defined in Ontology-as-code are backed by the datasources declared in your code definitions, and a [stream](/docs/foundry/data-integration/streams/) can be one of them. Review [Object with custom datasources ↗](https://github.com/palantir/osdk-ts/blob/main/packages/maker/README.md#object-with-custom-datasources) for the definition syntax.

## Can I use media sets with my Ontology and application?

Yes. You can use [media sets](/docs/foundry/data-integration/media-sets/) by defining a property with `type: mediaReference`.

## Do SuperRepo repositories receive managed upgrades?

No. The template that scaffolds your repository is a starting point only; once you [create a SuperRepo](/docs/foundry/superrepo/create-a-superrepo/), the generated files belong to your repository, and later changes to the template are not applied to it. Once created, the repository is yours to maintain: its dependencies, build configuration, and generated files.

The [Foundry CLI](/docs/foundry/superrepo/foundry-cli/) is upgraded separately and can update itself to the latest version:

```bash
foundry update self
```
