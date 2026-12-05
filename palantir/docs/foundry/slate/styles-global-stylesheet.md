---
title: "Documentation | Styles > Global stylesheets"
source_url: "https://www.palantir.com/docs/foundry/slate/styles-global-stylesheet/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Global stylesheets

In addition to allowing you to apply styles to your Slate application at the application level, the Styles Editor also allows you to create and add global stylesheets to your Slate application. Global stylesheets are stylesheets that exist at the [space](/docs/foundry/security/orgs-and-spaces/#spaces) level of Foundry and can be shared across other Slate applications in the same space, enabling you to create a unified look for all Slate applications.

Global stylesheets are not available for applications stored outside a space for example in a private folder. The user requires the `slate:edit-stylesheet` role on the space to create or update global stylesheets and `slate:view-stylesheet` on the space to use global stylesheets.

Enabling global stylesheets in your Slate application applies the stylesheets to the application, just as if they were added to the local styles of the Styles Editor. This allows these styles to be reused across projects in the same organization in order to maintain a consistent look-and-feel across some or all applications in a given organization or project. Changes made to these global stylesheets apply to all Slate applications that use them, which means that editors will not need to change all of their applications if the underlying style guide is changed.

When global stylesheets are enabled and at least one stylesheet is available, open **Styles** in the left sidebar and select **Global**. Use the **Select custom stylesheet** dropdown to choose a stylesheet.

:::callout{theme="warning"}
The global stylesheets support only CSS and do not support Less.
:::

By default, a stylesheet is not automatically added to a Slate application. Enable the toggle labeled **Not in use** to apply the selected stylesheet. The label changes to **In use** when enabled. Save the application to persist this selection.

Once a stylesheet has been enabled in an application, edits to the stylesheet will be immediately reflected and visible in the page. However, edits will not be saved to the global stylesheet until you select the **Update** button in the upper right. This allows you to test changes to the stylesheet without automatically affecting other Slate applications that may be using this stylesheet.

:::callout{theme="warning"}
Global stylesheets may be used by multiple Slate applications. Be careful when editing or deleting global stylesheets to ensure that any changes are intended to apply to all Slate applications, not just the currently viewed application.
:::
