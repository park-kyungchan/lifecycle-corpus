---
title: "Documentation | Managing Entities > Setting config overrides"
source_url: "https://www.palantir.com/docs/apollo/managing-entities/set-config-overrides/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Setting config overrides

Entities often need some amount of per-environment customization. When the default configurations are bundled with your Releases, Apollo’s **Config** capabilities can be used to override parts of your default configurations.

Config overrides can be specified from the **Config** tab of an Entity. In the editor, config overrides are shown overlaid on the default Product configuration that they override.

![Config editor](/docs/resources/apollo/managing-entities/config-overrides.png)

Configuration changes go through change requests and must be approved by an [Entity operator](/docs/apollo/core/authorization/). This creates a robust historical record of configuration changes, a clear audit and compliance trail for production Environments, and opportunities for validation.

Config overrides are defined as blocks which apply to ranges of versions for a Product. In the editor, each block is shown in a separate tab. The editor header describes the version range for which this config would apply, and the tab key relates to the starting version in the range.

The Product Release used for the displayed default config depends on the selected tab:

* For the tab whose version range includes the currently running version on the Entity, the editor shows the default config from the currently running Product Release.
* For the other tabs, the editor shows the default config from the greatest non-recalled Release on the Entity’s or Environment’s tracked [Release Channel](/docs/apollo/core/release-channels/) within the tab’s version range. If all matching Releases are recalled, the greatest matching Release is used.

If the currently running Product Release on the Entity is unknown, the editor displays a picker that allows you to manually select the default config version to view.

![The config editor is displayed, showing the default config version picker.](/docs/resources/apollo/managing-entities/config-with-picker.png)

To view the declared configuration overrides without the Product defaults, use the **View overrides only** toggle.

![The config editor is displayed, showing only config overrides with the View overrides only toggle enabled.](/docs/resources/apollo/managing-entities/config-overrides-only.png)

Apollo will *never* deploy a Release of a Product without a config override defined for that Release. That means that at minimum, an empty override block declaring support for a major version of a Product must be provided if you would like it to be deployed.

This example below declares basic support for any Product Release for major version 2. Note that no Releases of major version 1 or 3, or any other number would be able to deploy without an override block specifically for those major versions.

```yaml
2.0.0:
  overrides: {}
```

Different overrides can be provided for ranges of Releases of the Product. When a Release is deployed, the most specific override range for that Release is selected. This config resolution happens at the same time as an upgrade plan is recommended, so you can ensure that the most appropriate config is deployed along with the Release to avoid race conditions and edge cases with varying support for config values or feature flags.

In this example, there is declared support for any Release of the Product for major version 1 that is greater than or equal to `1.2.0`. There’s also declared support for any Release of major version 2. Some additional config override values will be provided to the Entity for any Release within major version 2 of `2.6.0` or later.

```yaml
2.6.0:
  overrides:
    debug-logging-enabled: true
2.0.0:
  overrides: {}
1.2.0:
  overrides: {}
```

This system of declaring support for versions of software and providing config values ahead of time ensures Apollo can always safely upgrade or downgrade your Releases based on new available Releases or updated Product recalls. This is also how you can remove support for an Entity for older Releases of your Product, or prevent installation of a new major version.

## Config for Helm charts

:::callout{theme="success"}
We recommend that you follow the [Helm naming conventions ↗](https://helm.sh/docs/chart_best_practices/values/#naming-conventions). Variable names should begin with a lowercase letter and words should be separated with camelcase.
:::

For Helm charts, the `overrides` for each range of versions will be provided as part of the Helm values overrides along with other Apollo Entity data. In addition, any [Environment Config](/docs/apollo/managing-environments/environment-config/) defined for the Helm chart Entity’s Environment will also be provided as part of the overrides for Helm values. For example:

```yaml
# Entity overrides
0.1.0:
  overrides:
    newerFeature: enabled
```

```yaml
# Environment Config
domainName: my-domain-name.com
numConnectionsAllowed: 5
```

The `overrides` block above declares specific values for any Release greater than or equal to `0.1.0`. For a Release `0.1.2`, the overrides along with the Environment Config would yield the following value overrides provided during Helm install.

```yaml
apollo:
  entity:
    id: aeid:my-dev-environment:helm-chart:my-helm-chart
  product:
    group: com.palantir.apollo-test
    name: my-helm-chart
    version: 0.1.2
  environment:
    id: my-dev-environment
    domainName: my-domain-name.com
    numConnectionsAllowed: 5
  secrets:
    my-apollo-secret: name-of-secret-in-k8s
  defaultArtifactStoreURI: containers.example.com
  imagePullSecrets:
    - name-of-dockerconfigjson-secret-in-k8s
newerFeature: enabled
```

The `apollo` block is injected by the Helm agent to ensure your chart always has access to Entity and Environment data that may be critical. The top-level keys of the `overrides` block will be injected as top-level keys within the Helm values overrides. You can use any of these keys within your Helm chart templates. For example, to reference the name of your product in a chart template, you can use the syntax `{{ .Values.apollo.product.name }}`.
