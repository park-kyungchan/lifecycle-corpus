---
title: "Documentation | Object types > Object instance icons"
source_url: "https://www.palantir.com/docs/foundry/object-link-types/object-instance-icons/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Object instance icons \[Beta]

:::callout{theme="neutral" title="Beta"}
Object instance icons are in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development. Contact Palantir Support to request access to object instance icons.
:::

By default, every object displays the icon of its [object type](/docs/foundry/object-link-types/object-types-overview/). **Object instance icons** enable each object to display its own icon based on its property values. For example, each object of an `Aircraft` object type could display a photo of the aircraft or a custom symbol labeled with the aircraft's `tail number`.

You can configure object instance icons from the following sources:

* **Custom symbols:** Symbol types that you create and manage in the Symbols Management application. You can set each parameter of a custom symbol to a static value or to the value of an object property.
* **Media references:** Images stored in [media sets](/docs/foundry/media-sets-advanced-formats/media-overview/) and referenced by a [media reference](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references) property of the object type.

Applications that support object instance icons, such as Object Explorer, display them in place of the object type icon. Applications are progressively rolling out support for object instance icons; applications that do not support them yet continue to display the object type icon.

## Configure object instance icons

You can configure and preview object instance icons in the **Configure instance icon** dialog.

To configure object instance icons, follow the steps below:

1. Navigate to **Ontology Manager** and select the object type for which you want to configure object instance icons.
2. Select the object type's icon to open the icon picker.
3. Select **Configure instance icon** at the bottom of the icon picker. <br><br>
   ![The icon picker of an object type includes a Configure instance icon button at the bottom.](/docs/resources/foundry/object-link-types/object-instance-icons-icon-picker.png) <br><br>
4. Add one or more [custom symbol sources](#add-a-custom-symbol-source) or [media reference sources](#add-a-media-reference-source), then [order the sources](#how-foundry-selects-an-objects-icon) in the **Sources** panel. <br><br>
   ![The Configure instance icon dialog lists the icon sources of the object type and shows a preview of the icon.](/docs/resources/foundry/object-link-types/object-instance-icons-configure-dialog.png) <br><br>
5. Select **Save** to apply the configuration to the object type and close the dialog.
6. [Save your changes to the Ontology](/docs/foundry/ontology-manager/save-changes/).

### Add a custom symbol source

You can add multiple custom symbols as sources. If a custom symbol has parameters, provide a static value for each parameter or map it to a property of the object type.

![In the Configure instance icon dialog, a custom symbol parameter is mapped to a property of the object type.](/docs/resources/foundry/object-link-types/object-instance-icons-parameter-mapping.png)

You can only map symbol parameters to properties that are saved to the Ontology.

### Add a media reference source

You can add multiple media reference properties of the object type as sources.

## How Foundry selects an object's icon

An object type can have multiple icon sources. For each object, Foundry tries the sources in order and displays the icon from the first source that produces one. If no source produces an icon, the object displays the object type icon.

Foundry tries the next source in the following cases:

* **Custom symbol sources:**
  * A property used by a required parameter has no value for the object.
  * The custom symbol type does not exist, was deleted, or the user viewing the object cannot access it.
  * No compatible version of the custom symbol type can be loaded. If the latest compatible version cannot be loaded, Foundry may use an older compatible version instead.
* **Media reference sources:** The property has no value for the object, or the user viewing the object cannot view the media item.

If the configuration of a custom symbol source is broken, for example because a property used by a parameter cannot be found, Foundry does not try the next source. The object then displays the object type icon.

We recommend ordering sources from most to least specific. For example, place a media reference source with aircraft photos first, followed by a custom symbol source that only uses static values. Aircraft without a photo then display the custom symbol instead of the object type icon.

![With a media reference source followed by a custom symbol source, an object with a photo displays the photo and an object without a photo displays the custom symbol.](/docs/resources/foundry/object-link-types/object-instance-icons-source-fallback.png)

## Supported parameter types

The following table lists the property base types that are compatible with common custom symbol parameter types:

| Symbol parameter type | Compatible property base types |
|-----------------------|--------------------------------|
| String, symbol identification code (SIDC) | `String` |
| Boolean | `Boolean` |
| Integer | `Short`, `Integer`, `Long` |
| Decimal | `Float`, `Double`, `Decimal` |
| Geoshape | `Geopoint`, `Geoshape`, depending on the geometry types that the parameter accepts |

## Limitations

* Custom symbol parameters do not yet support struct fields, arrays, or nested symbols. You can only use a custom symbol type as a source if you can set a value for each of its required parameters.
* Some applications do not support object instance icons yet and still display the object type icon.
