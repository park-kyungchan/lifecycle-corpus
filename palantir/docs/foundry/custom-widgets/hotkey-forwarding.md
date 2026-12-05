---
title: "Documentation | Custom widgets > Hotkey forwarding"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/hotkey-forwarding/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Hotkey forwarding

Custom widgets automatically forward global Foundry hotkeys to the parent application, for example, to open and close the Foundry sidebar. The message log at the bottom of the custom widgets playground can be used to view which hotkeys have been set and when they have been forwarded. `keydown` events with `defaultPrevented` are not forwarded.

A minimum version of `3.85.0` of [`@osdk/widget.client-react` ↗](https://www.npmjs.com/package/@osdk/widget.client-react) is required for this functionality.
