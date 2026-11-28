---
title: "Documentation | SuperRepo > Coming in the future"
source_url: "https://www.palantir.com/docs/foundry/superrepo/in-development/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-11-28"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Coming in the future

:::callout{theme="neutral" title="Beta"}
SuperRepo is in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development.
:::

SuperRepo is where the Foundry developer experience is heading. The capabilities on this page are in active development, are not available yet, and may change.

For any questions about SuperRepo, create a post in the [Palantir Developer Community ↗](https://community.palantir.com/) using the [`superrepo` tag ↗](https://community.palantir.com/tag/superrepo). Posts also help the team prioritize which of the capabilities on this page to build first.

## Functions

Function support is expanding beyond [TypeScript v2 functions](/docs/foundry/functions/typescript-v2-getting-started/). [Python functions](/docs/foundry/functions/python-getting-started/) are next: you will be able to define, test, and deploy Python alongside your TypeScript functions in the same repository, using the same preview and deployment workflow. The remaining capabilities in this section follow from that foundation.

Beyond additional languages, functions are gaining reach in two directions. An agent engine and Agent SDK will let you define custom pro-code [agents](/docs/foundry/agents/overview/) that interact with your Ontology, bringing agent development into the same repository as the domain model those agents operate on. External source support will let your SuperRepo functions call APIs outside the Palantir platform, so integrations no longer need to live in a separate component.

## Platform coverage

Beyond functions, the set of components a SuperRepo can declare will grow to cover more of the platform.

[Automate](/docs/foundry/automate/overview/) is among the additions in progress: pro-code automations defined natively against your [Ontology-as-code](/docs/foundry/superrepo/core-concepts/#ontology-as-code) and [Ontology SDK](/docs/foundry/ontology-sdk/overview/) definitions, so that the triggers and effects acting on your objects are versioned and deployed alongside the objects themselves. Data pipeline support is also planned, which would bring the transformation layer that produces your object data into the same repository and release cycle as the Ontology it backs.

For the components you can declare today, review [Core concepts](/docs/foundry/superrepo/core-concepts/) and [Advanced workflows](/docs/foundry/superrepo/advanced-workflows/). The [FAQ](/docs/foundry/superrepo/faq/) covers capabilities that a SuperRepo does not yet support.
