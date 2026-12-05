---
title: "Documentation | Settings > Typography"
source_url: "https://www.palantir.com/docs/foundry/workshop/typography/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Typography

Use typography settings to choose a font and adjust text size across your Workshop module. For guidance on arranging your application, see [application design best practices](/docs/foundry/workshop/application-design-best-practices/).

## Select a font

1. Open your module in Edit mode and select **Settings**.
2. Find **Module appearance** and open the **Typography** dropdown. If your module has an **Application Theme** setting, select **Edit theme** to find **Typography** there.
3. Select **Source Sans Pro**, the default Foundry font, or choose a font under **System fonts**.

System fonts include Arial, Courier New, Georgia, Helvetica, Monaco, Times New Roman, and Verdana. The selected font must be installed on the viewer's device; otherwise, Workshop uses the default Foundry font.

## Adjust font size

Under **Settings** > **Module appearance**, use **Adjust Font Size** to enter a value from `0.4` to `0.85`. This control uses the CSS `font-size-adjust` property; the value does not specify a pixel size. Smaller values reduce the text size, and larger values increase it. Clear the value to restore the default sizing.

Preview the module with your chosen font and size to check that labels remain readable and fit their containers.

## Use a custom typeface

1. Open the **Typography** dropdown and select **Custom typeface**.
2. Enter the name of a font installed on your device.

Workshop applies the custom typeface only when it is installed on the viewer's device. Other viewers see the default Foundry font if the typeface is unavailable. You cannot upload or store a custom font file through these settings. Use a font available on your users' devices when consistent rendering is required.
