---
title: "Documentation | Custom widgets > Embedding a widget in Workshop"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/embedding-in-workshop/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Embedding a widget in Workshop

To embed a widget in [Workshop](/docs/foundry/workshop/overview/), start by adding a **custom widget** component to your Workshop:

![Select custom widget renderer.](/docs/resources/foundry/custom-widgets/workshop-custom-widgets.png)

In the new **Widget setup** tab, find **Select** to select the widget set and version to use.

:::callout{theme="warning"}
A brand-new widget must be published at least once before the new widget appears in the widget set and version selector. After the new widget's first release, you can use [dev mode](/docs/foundry/custom-widgets/development/) to preview unpublished changes to the widget's code, parameters, and events directly in Workshop.
:::

## Configure parameters and events

You can bind the **parameters** your widget uses to Workshop variables to allow passing data in and out of the Workshop state. For information on the different parameter types available, see [parameters and events](/docs/foundry/custom-widgets/parameters-and-events/).

You can use **events** to allow widgets to update the parameter values. You can also bind these events to [Workshop events](/docs/foundry/workshop/concepts-events/) such that when a widget fires an event, it will also trigger a Workshop event.

Widget parameters and events can be bound to Workshop variables and events in the **Widget setup** panel:

<img src="./media/workshop-parameters-and-events.png" alt="Events and parameters configuration." width=350 />

## Limitations

By default, custom widgets reload when they are removed from the page and later displayed again. To preserve local state across navigation, configure [widget display optimization](/docs/foundry/workshop/widget-display-optimization/) to keep the widget mounted. You can also store custom widget data in Workshop variables passed to the widget.

## Troubleshooting

For help with browser performance issues, crashes, or unexpected behavior, see [Troubleshooting](/docs/foundry/custom-widgets/troubleshooting/).
