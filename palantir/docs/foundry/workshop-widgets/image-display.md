---
title: "Documentation | Media processing > Image display"
source_url: "https://www.palantir.com/docs/foundry/workshop-widgets/image-display/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Image display

The **Image display** widget displays an image from a [media reference](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references) property on an object. The image must be stored in a media set.

## Configure the widget

To select the image to display:

1. Set **Object set with a single object** to an object set variable containing the object with the image.
2. Set **Image media reference property** to the property containing the image's media reference.
3. Optionally, enable **Display original image** to load the original image. This option is disabled by default.

The input object set must contain exactly one object, and the selected property must reference an image stored in a media set. The widget cannot display an image if the set is empty, contains multiple objects, or has no valid image media reference.

To display an image from a URL, a Foundry RID, or a Base64-encoded string, use the [Media Preview widget](/docs/foundry/workshop-widgets/media-preview/).
