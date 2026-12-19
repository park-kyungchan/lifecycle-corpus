---
title: "Documentation | Metadata > Visibility"
source_url: "https://www.palantir.com/docs/foundry/object-link-types/metadata-visibility/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Visibility

Object types, properties, link types, shared properties, and interface properties each have a **visibility** setting. Visibility tells user applications how prominently to display a resource. Use visibility to curate the Ontology that your users experience: bring the most important object types and properties to the front, and keep technical resources out of the way.

Visibility can take one of three values:

* **Prominent:** Applications show the resource first. Many applications use prominent properties as their default selection when a builder has not chosen specific properties.
* **Normal:** Applications show the resource in the usual way. New resources have `normal` visibility by default.
* **Hidden:** Applications can leave the resource out of search and default displays. Behavior varies by application. For details, review [How applications use visibility](#how-applications-use-visibility).

You can set visibility when you [edit an object type](/docs/foundry/object-link-types/edit-object-type/), [edit properties](/docs/foundry/object-link-types/edit-properties/), [edit a link type](/docs/foundry/object-link-types/edit-link-types/), [edit a shared property](/docs/foundry/object-link-types/edit-shared-property/), or [edit an interface](/docs/foundry/interfaces/edit-interface-definition/). When you give an object type the [`promoted` status](/docs/foundry/object-link-types/metadata-statuses/#promoted-status-object-types-only), its visibility changes to `prominent` automatically.

:::callout{theme="warning"}
Visibility is display metadata, not an access control. It does not stop users from accessing a resource or its data. To control who can see objects and property values, use [object and property security policies](/docs/foundry/object-permissioning/object-security-policies/) or [data source permissions](/docs/foundry/object-permissioning/managing-object-security/).
:::

## How applications use visibility

The following table lists documented application behavior for object type and property visibility.

| Application | Prominent | Hidden |
|-------------|-----------|--------|
| [Object Views](/docs/foundry/object-views/overview/) | The [standard Object View](/docs/foundry/object-views/standard-object-views/) shows prominent properties at the top. [Default configured Object Views](/docs/foundry/object-views/config-overview/) and [panel views](/docs/foundry/object-views/config-panel-views/) list prominent properties. If an object type has no prominent properties, the default full Object View lists all properties that are not hidden. | The standard Object View and default configured views do not show hidden properties. The Properties widget leaves hidden properties out when it shows all properties, but a Properties widget configured with specific properties can include hidden properties. |
| [Object Explorer](/docs/foundry/object-explorer/overview/) | [Search results](/docs/foundry/object-explorer/search-objects/#sorting-results) show prominent object types first. The [default exploration layout](/docs/foundry/object-explorer/explore-charts/) shows one chart for each prominent property. | Hidden object types and properties never appear in search results or anywhere else in Object Explorer. |
| [Quicksearch](/docs/foundry/compass/quicksearch/) | Quicksearch searches object instances on up to 250 object types and puts prominent object types first. | Quicksearch does not search object instances of hidden object types. Hidden object types can still appear as object type results. |
| [Workshop](/docs/foundry/workshop/overview/) | The [Links](/docs/foundry/workshop-widgets/links/) widget shows prominent properties in hover previews by default. | — |
| [Quiver](/docs/foundry/quiver/overview/) | The object type search menu has a tab for prominent object types. A [transform table](/docs/foundry/quiver/cards-transform-table/) created from an object set has a column for each prominent property. | — |
| [Notepad](/docs/foundry/notepad/overview/) | The [Object card](/docs/foundry/notepad/widgets-object-card/) widget and [object property hover previews](/docs/foundry/notepad/widgets-object-property/) show prominent properties by default. | — |
| [Action forms](/docs/foundry/action-types/overview/) | [Object parameter dropdown menus](/docs/foundry/action-types/parameters-filter/) show the prominent properties of each object. | — |
| [AIP Analyst](/docs/foundry/aip-analyst/overview/) | — | AIP Analyst can search hidden object types. Users can [limit the search scope](/docs/foundry/aip-analyst/using-aip-analyst/#limit-search-scope) by visibility to leave them out. |
| [Ontology Manager](/docs/foundry/ontology-manager/overview/) | The home page shows a section of prominent object types to users who are new to the Ontology. | You can [filter object types and link types](/docs/foundry/ontology-manager/navigation/#home-page-filters) by visibility. Hidden resources remain visible to Ontology builders. |

## Best practices

Visibility is one of the simplest ways to make a large Ontology easier to use. Builders often leave every resource at `normal` visibility, so users see every object type and property with equal weight. Review visibility as part of your [Ontology design](/docs/foundry/ontology/ontology-best-practices/) and use the following guidelines:

1. **Make a small number of properties prominent:** Choose the properties that identify an object and that users need first, such as a name, status, or key date. Prominent properties drive the default display in many applications, so a long list of prominent properties reduces their value.
2. **Hide technical properties:** Hide internal IDs, foreign key properties that only back link types, and pipeline metadata that users do not need to see. If you do not need a column at all, remove it from the object type instead. Read more about the [Kitchen Sink anti-pattern](/docs/foundry/ontology/ontology-anti-patterns/#anti-pattern-the-kitchen-sink).
3. **Make core object types prominent:** Set the object types that represent your most important entities to `prominent` so that users find them first in search. Consider the [`promoted` status](/docs/foundry/object-link-types/metadata-statuses/#promoted-status-object-types-only) for core object types that a central team manages.
4. **Hide supporting object types:** Hide object types that exist only to support other workflows and that users should not browse directly.
5. **Combine visibility with other metadata:** Use visibility together with [statuses](/docs/foundry/object-link-types/metadata-statuses/), [object type groups](/docs/foundry/object-link-types/type-groups/), and clear descriptions to help users understand which resources to rely on.
