---
title: "Documentation | Custom widgets > Use Ontology SDK (OSDK) in a widget set"
source_url: "https://www.palantir.com/docs/foundry/custom-widgets/use-osdk/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Use Ontology SDK (OSDK) in a widget set

You can use OSDK in a widget set by following the steps outlined in each section below.

## Configure an OSDK for your widget set

To configure an Ontology SDK (OSDK) for your widget set, navigate to the overview page of your widget set and then select **Configure SDK** in the top bar on the page.

![Configure SDK options.](/docs/resources/foundry/custom-widgets/configure-sdk.png)

Then, select an ontology and the specific resources that you would like to access from your widget.

### Enable Ontology APIs

You also need to enable the Ontology APIs for your widget set so that API calls made from the OSDK can succeed. This action can be performed by a user with the **Information Security Officer** default enrollment role. Alternatively, a user with a custom enrollment role that grants the **Enable widget set unscoped API access** workflow can also perform this action.

## Install the OSDK in your widget

After the above steps have been completed, you can start using your OSDK in your widget set. To do so, ensure that `@custom-widget/sdk` is listed in your package.json and properly installed using the following JSON:

```json tab="JSON"
{
    // ...
    "dependencies": {
        // ...
        "@custom-widget/sdk": "latest"
    }
}
```

If you selected the **In Foundry** option during creation, then you are using a Foundry code repository. Your project `.npmrc` file should already be set up to resolve NPM dependencies including your OSDK package from Foundry and this file **should not be modified**.

If you selected the **Outside of Foundry** option and did not generate an OSDK package during creation, you must manually configure NPM to be able to resolve your OSDK package from Foundry. This can be done by setting up a `.npmrc` file in your project root with the following contents:

```
//<EXAMPLE>.palantirfoundry.com/artifacts/api/:_authToken=${FOUNDRY_TOKEN}
@custom-widget:registry=https://<EXAMPLE>.palantirfoundry.com/artifacts/api/repositories/<ri.widgetregistry..widget-set.LOCATOR>/contents/release/npm/
```

The above snippet tells NPM to resolve the `@custom-widget` scope from Foundry and auth with the `FOUNDRY_TOKEN` environment variable. You should replace the `<EXAMPLE>` and `<ri.widgetregistry..widget-set.LOCATOR>` placeholders with the specific values for your Foundry instance and widget set RID.

## Configure the OSDK in your widget

Ensure that your client is configured with the `baseUrl` set to `window.location.origin`. You can use the `createFoundryWidgetTokenProvider()` helper to provide a placeholder value for the auth token, as any access to the ontology would use the user's token and adhere to the user's permissions at runtime. Review the following code snippet:

```TypeScript tab="TypeScript"
import { createClient } from "@osdk/client";
import { $ontologyRid } from "@custom-widget/sdk";
import { createFoundryWidgetTokenProvider } from "@osdk/widget.client";

const client = createClient(
    window.location.origin,
    $ontologyRid,
    createFoundryWidgetTokenProvider(),
);
```

## Use the OSDK

Refer to your OSDK's documentation to learn more about usage by selecting the **SDK docs** option on the top bar of your widget set.

![SDK docs option.](/docs/resources/foundry/custom-widgets/view-sdk-docs.png)

## Refresh host data on action

When a widget applies an Ontology action using OSDK that modifies data backing an object set parameter, the host application's data can become stale.

To address this, you can enable the `refreshHostDataOnAction` option, which causes the host application (such as Workshop) to automatically refresh any object set parameters passed to the widget after it applies an Ontology action. No additional configuration is required from the application builder in Workshop.

Newly-created widget sets have this option enabled at the plugin level by default. For existing widget sets, you can enable it manually as described below.

To set this as the default for all widgets in a widget set, configure the `defaults` option in the Vite plugin:

```TypeScript tab="vite.config.ts"
import FoundryWidgetPlugin from "@osdk/widget.vite-plugin";
import { defineConfig } from "vite";

export default defineConfig({
    plugins: [
        FoundryWidgetPlugin({
            defaults: {
                refreshHostDataOnAction: true,
            },
        }),
    ],
});
```

To override the plugin-level default for an individual widget, set `refreshHostDataOnAction` in the widget configuration file:

```TypeScript tab="myWidget.config.ts"
import { defineConfig } from "@osdk/widget.client";

export default defineConfig({
    id: "myWidget",
    name: "My Widget",
    description: "An example widget",
    type: "workshop",
    refreshHostDataOnAction: false, // overrides the plugin-level default
    parameters: {},
    events: {},
});
```

## Supported endpoints

A number of endpoints from the Admin namespace can be used within custom widgets:

* [Get Current User](/docs/foundry/api/admin-v2-resources/users/get-current-user/)
* [Get User](/docs/foundry/api/admin-v2-resources/users/get-user/)
* [Get Users Batch](/docs/foundry/api/admin-v2-resources/users/get-users-batch/)
* [Get Profile Picture Of User](/docs/foundry/api/admin-v2-resources/users/get-profile-picture-of-user/)
* [Search Users](/docs/foundry/api/admin-v2-resources/users/search-users/)
* [List Current Groups](/docs/foundry/api/admin-v2-resources/groups/list-current-groups/)
* [Get Group](/docs/foundry/api/admin-v2-resources/groups/get-group/)
* [Get Groups Batch](/docs/foundry/api/admin-v2-resources/groups/get-groups-batch/)
* [List Marking Categories](/docs/foundry/api/admin-v2-resources/marking-categories/list-marking-categories/)
* [List Markings](/docs/foundry/api/admin-v2-resources/markings/list-markings/)
* [Get CBAC Banner](/docs/foundry/api/admin-v2-resources/cbac-banners/get-cbac-banner/)
* [Get CBAC Marking Restrictions](/docs/foundry/api/admin-v2-resources/cbac-marking-restrictions-objects/get-cbac-marking-restrictions/)

Map tile requests made using a [map tile layer parameter](/docs/foundry/custom-widgets/map-tiles/) are also supported.

When Ontology APIs are [enabled](#enable-ontology-apis), additional endpoints can also be used. This includes all endpoints from the following namespaces:

* [Ontologies](/docs/foundry/api/ontologies-v2-resources)
* [Functions](/docs/foundry/api/functions-v2-resources)

and these individual endpoints:

* [Upload Media](/docs/foundry/api/media-sets-v2-resources/media-sets/upload-media/)

## Limitations

Currently, widgets do not support the following Foundry API features:

* Object set subscriptions
* APIs not listed in the [supported endpoints](#supported-endpoints)
