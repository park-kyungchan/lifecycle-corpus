---
title: "Documentation | Custom widgets > Open a URL in Workshop"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/open-url-in-workshop/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Open a URL in Workshop

To open a URL from a custom widget in Workshop, emit an [event](/docs/foundry/custom-widgets/parameters-and-events/) and configure it in Workshop to trigger an `Open URL` Workshop event as a side effect.

This can be a simple static string URL, or a string variable URL that may be bound to a [parameter](/docs/foundry/custom-widgets/parameters-and-events/) and updated in the same custom widget event.

:::callout{theme="warning"}
An asynchronous variable may not update before the `Open URL` event is run. For example, a direct update of a string variable URL as part of the custom widget event is synchronous, but a downstream variable transform to build the string variable URL would be asynchronous.
:::

!["Open URL" Workshop event configuration.](/docs/resources/foundry/custom-widgets/workshop-open-url-event.png)

When opening external URLs, this may trigger a warning dialog.

![External link dialog in Workshop.](/docs/resources/foundry/custom-widgets/workshop-open-external-link-dialog.png)
