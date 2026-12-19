---
title: "Documentation | Managing Modules > Create, edit, and delete a Module"
source_url: "https://www.palantir.com/docs/apollo/managing-modules/create-module-ui/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Create, edit, and delete a Module

This page outlines how to:

* [Create Modules](#create-a-module)
* [Edit Modules](#edit-a-module)
* [Delete Modules](#delete-a-module)

## Create a Module

### Prerequisites

You must have Product Release creation permissions to access the Module creation interface.

The examples below use a Module that contains Products related to an application control plane.

### Configure the Module

To create a new Module, navigate to the **Software Catalog** and select **Create new Module…** from the **Actions** dropdown.

#### Name and description

You can configure the Module's name and description in the following fields:

| Field | Example value |
| --- | --- |
| **Module ID** | `control-plane-module` |
| **Module display name** | `Control Plane Module` |
| **Module description** | `Entities required for the application control plane.` |

![The Module details form contains the control plane Module ID, display name, and description.](/docs/resources/apollo/managing-modules/create-module-ui-details.png)

Select **Next** to configure the Module's Entities and variables.

### Entities

You can define specific configuration for each Entity of the Module in **Module contents**. Select **Add**, then **Add Product**, choose a Product, and select **Add**. Select **Save** after configuring the Entity.

![The Module contents editor lets you add Products, submodules, and more to your Module.](/docs/resources/apollo/managing-modules/create-module-ui-add-contents.png)

When you refer to a [variable](/docs/apollo/core/modules/#variables), the value should be surrounded by double curly brackets and should include the `moduleVariable` prefix before the variable name. For example, you can refer to the `myNamespace` variable by writing `{{ moduleVariable.myNamespace }}`.

The following shows the configuration options for Helm chart and Terraform Module Entities. Installation defaults, secrets, and dependency settings are available under **Advanced settings** in the Entity editor.

::::tabs{dataTabsNames="Helm Chart$tab-separator$Terraform Module"}
:::div
A Helm chart Entity manages a Helm chart deployed in your Environment.

![The Helm chart Entity editor shows the Product, namespace, and config override settings.](/docs/resources/apollo/managing-modules/create-module-ui-helm-chart.png)

| Field | Required | Description |
| --- | --- | --- |
| **Entity type** | Yes | Identifies the Entity type. Determined by the selected Product. |
| **Product ID** | Yes | The [Product ID](/docs/apollo/core/products-releases-versions/#products) of the Entity, which is the `groupId:artifactId` of the Product's [Maven coordinate](/docs/apollo/core/products-releases-versions/#maven-coordinates). |
| **Entity name** | Yes | An identifier for the Entity. Defaults to the `artifactId` from the Entity's Product ID. |
| **K8s namespace** | Yes | The Kubernetes namespace that the Entity should be installed in. |
| **Ignored dependencies** | No | Apollo will ignore any [Product dependency constraints](/docs/apollo/core/plans-and-constraints/#product-dependencies-constraint) for the Products you list in the ignored dependencies. If there are none, leave the list empty. |
| **Config overrides** | No | You can define [Entity config overrides](/docs/apollo/managing-entities/set-config-overrides/#setting-config-overrides) in this editor. The editor accepts versioned YAML with an `overrides` block. |
| **Install config overrides** | No | Config overrides that are applied only when an Entity is first installed. After creation, these keys become Entity-owned and are not updated by the Module. Requires **Merge**. See [Install-only config overrides](#install-only-config-overrides) for details. |
| **Sync with existing Entity config overrides** | No | Determines how Apollo handles existing config overrides for an Entity when installing a Module or updating an existing Module installation. The creation form initially selects **Merge**. See [Managing config overrides with Modules](#evolving-a-module-managing-config-overrides-with-modules) for options. |
| **Uninstall this Entity** | No | If enabled, Apollo will mark the Entity for removal when the Module is installed. If the Entity does not exist in the Environment, Apollo will ignore this Entity during Module installation. |
| **Secret requirements** | No | You can specify a list of secret names and a list of associated secret keys that must exist before the Module is installed or upgraded. The Module installation interface will guide users through setting up the correct secrets for the Entities that have this field set. |
| **Dependency groups** | No | You can assign the Entity to one or more [dependency groups](/docs/apollo/managing-environments/environment-settings/#dependency-groups). Entities will only consider dependencies satisfied if they share at least one group with the dependent Entity. If not specified, the Entity defaults to the `default` group. |
| **Dependency group overrides** | No | You can override the default dependency group behavior for specific dependencies. This allows you to specify which groups to search when resolving dependencies for particular Products. Use the wildcard `*` to allow the Entity to satisfy dependencies from any group. |

![The advanced Entity settings include secret requirements and dependency groups.](/docs/resources/apollo/managing-modules/create-module-ui-advanced-settings.png)
:::

:::div
A Terraform Module Entity manages the infrastructure defined by a Terraform module.

![The Terraform Module Entity editor shows the Product and account settings.](/docs/resources/apollo/managing-modules/create-module-ui-terraform-module.png)

| Field | Required | Description |
| --- | --- | --- |
| **Entity type** | Yes | Identifies the Entity type. Determined by the selected Product. |
| **Product ID** | Yes | The [Product ID](/docs/apollo/core/products-releases-versions/#products) of the Entity, which is the `groupId:artifactId` of the Product's [Maven coordinate](/docs/apollo/core/products-releases-versions/#maven-coordinates). |
| **Account ID** | No | The account ID where the Terraform Module Entity is installed. |
| **Entity name** | Yes | An identifier for the Entity. Defaults to the `artifactId` from the Entity's Product ID. |
| **Ignored dependencies** | No | Apollo will ignore any [Product dependency constraints](/docs/apollo/core/plans-and-constraints/#product-dependencies-constraint) for the Products you list in the ignored dependencies. If there are none, leave the list empty. |
| **Install config overrides** | No | Config overrides that are applied only when an Entity is first installed. After creation, these keys become Entity-owned and are not updated by the Module. See [Install-only config overrides](#install-only-config-overrides) for details. |
| **Uninstall this Entity** | No | If enabled, Apollo will mark the Entity for removal when the Module is installed. If the Entity does not exist in the Environment, Apollo will ignore this Entity during Module installation. |
| **Secret requirements** | No | You can specify a list of secret names and a list of associated secret keys that must exist before the Module is installed or upgraded. The Module installation interface will guide users through setting up the correct secrets for the Entities that have this field set. |
| **Dependency groups** | No | You can assign the Entity to one or more [dependency groups](/docs/apollo/managing-environments/environment-settings/#dependency-groups). Entities will only consider dependencies satisfied if they share at least one group with the dependent Entity. If not specified, the Entity defaults to the `default` group. |
| **Dependency group overrides** | No | You can override the default dependency group behavior for specific dependencies. This allows you to specify which groups to search when resolving dependencies for particular Products. Use the wildcard `*` to allow the Entity to satisfy dependencies from any group. |

![The Terraform Module advanced settings include dependency groups and overrides for individual Products.](/docs/resources/apollo/managing-modules/create-module-ui-terraform-dependencies.png)

To configure Terraform **Config overrides** or synchronization behavior, use the [Apollo CLI workflow](/docs/apollo/managing-modules/create-module/#entities). These fields are not exposed in the Terraform Module Entity editor.
:::
::::

:::callout{theme="neutral"}
If an Entity with the same name already exists, Apollo will overwrite the existing Entity's settings to match that in the Module definition.
:::

##### Entity installation order

You can control the installation order of Entities in a Module by declaring [Product dependencies](/docs/apollo/apollo-product-specification/product-dependencies/) in the Product Release manifest.

When a Module is installed on an Environment and consequently Entities are declared, Apollo will compute the Product dependency relationships between every Entity as part of constraint evaluation. This will determine the installation order of Entities.

For example, suppose you have a Module with a database Entity and an application Entity. To ensure the database is installed before the application, the manifest for the application Product Releases must specify a dependency on the database using the [`product-dependencies` extension](/docs/apollo/apollo-product-specification/product-dependencies/).

Learn more about [publishing Product Releases with dependencies](/docs/apollo/managing-products/publishing-helm-charts/) and the detailed rules for [install ordering](/docs/apollo/apollo-product-specification/product-dependencies/#install-ordering).

#### Submodules

You can create a [Composite Module](/docs/apollo/managing-modules/composite-modules/) by referencing other existing Modules in **Module contents**. This enables you to manage complex configurations by breaking them down into smaller, reusable components.

Select **Add**, then **Add submodule**, choose a **Module**, and select **Add**. For each submodule, you should define the following configuration items:

* **Name:** The name of the Module to be used as a submodule. This must be a Module that already exists in Apollo.
* **Version:** The [version](#module-versions) of the Module to be used as a submodule. The provided version is immutable for a given version of the parent Module; a new version of the parent Module has to be created to update the included submodule.
* **Key** (optional): When the same Module is used as a submodule multiple times, a unique key is required to differentiate between them.
* **Variable overrides** (optional): Allows for overriding variables defined in the submodule. An override can either hardcode a value, or map the submodule's variable to a variable defined in the parent Module.
* **Entity overrides** (optional): Allows for overriding configurations and secrets of Entities defined in the submodule. This can be used to customize the behavior of the submodule within the parent Module. Expand the submodule in the contents tree, select an Entity, and select **Edit** to configure its overrides.

Below is an example of a composite Module named `control-plane-module`. The parent Module defines a string variable named `parentNamespace` with a default value of `default` and includes the following submodules:

| Submodule | Version | Variable overrides |
| --- | --- | --- |
| `backend-module` | `0.3.0` | Map `myNamespace` to the parent Module's `parentNamespace` variable. |
| `frontend-module` | `0.2.0` | Set `enableExperimentalFeature` to the fixed value `true`. |

![The backend submodule editor shows its version and variable overrides.](/docs/resources/apollo/managing-modules/create-module-ui-submodule.png)

To configure a variable override, open the override action beside the variable. Choose **Select from compatible variables** to reference a parent Module variable.

![The variable override dialog maps the submodule namespace to the parentNamespace variable.](/docs/resources/apollo/managing-modules/create-module-ui-variable-mapping.png)

Choose **Hardcode a value** to specify a fixed value.

![The variable override dialog sets the experimental feature variable to true.](/docs/resources/apollo/managing-modules/create-module-ui-hardcoded-override.png)

Select **Submit**, then select **Save** in the submodule panel.

In this example, `control-plane-module` includes two submodules: `backend-module` and `frontend-module`. The `myNamespace` variable defined in `backend-module` is overridden to instead use the value provided for the `parentNamespace` variable defined in the parent Module. The `enableExperimentalFeature` variable defined in `frontend-module` is hardcoded to `true`. A value for it will not be required to be provided at install time. For more detail on building Modules from submodules, see [Module composition](/docs/apollo/managing-modules/composite-modules/).

#### Restrictions

You can apply restrictions on how the Module can be used. Restrictions are configured through the [Apollo CLI workflow](/docs/apollo/managing-modules/create-module/#restrictions); the Module creation interface does not expose these settings.

##### Installation restrictions

You can disallow new installations of a Module. Consider applying this restriction to Modules that will only be used as submodules in other [composite Modules](/docs/apollo/managing-modules/composite-modules/).

##### Submodule usage restrictions

You can prevent parent [composite Modules](/docs/apollo/managing-modules/composite-modules/) from applying Entity overrides to your submodule. When Entity overrides are disallowed:

* Parent Modules cannot use **Entity overrides** to modify the configuration for Entities in your Module, such as config overrides, secret requirements, or ignored dependencies. Attempts to create a composite Module with Entity overrides will fail validation.
* Parent Modules can still use **Variable overrides** to customize your Module's behavior.

For example, a database Module might have config overrides that are not intended for parent Modules to customize. When this `database-module` is used as a submodule in a [composite Module](/docs/apollo/managing-modules/composite-modules/), the composite Module cannot modify any config overrides.

### Variables

You can define any [variables](/docs/apollo/core/modules/#variables) for the Module in the **Module variables** section. Expand the section and select **Add** to define a variable.

![The Module variables editor allows you to add variables for your Module.](/docs/resources/apollo/managing-modules/create-module-ui-add-variables.png)

For each variable, you should define the following configuration items:

* **Name:** The name of the variable, for example `myNamespace`.
* **Type:** The type of the variable. Currently, Apollo supports two main types of variables:
  * Standard string variables with **Type** set to **String**.
  * [Preset variables](#preset-variables) using **Options** and **String preset** together.

You can only reference a variable using the curly brace syntax (`{{ moduleVariable.myNamespace }}`) if it is defined in **Module variables**. If you delete a variable, remove all references to it before publishing the Module.

#### String variables

String variables allow you to input text values when installing a Module. String variables have the following specific configuration options:

* **Description:** A description for the variable that provides guidance to users when installing the Module.
* **Default value** (optional): Default value for the variable when installing a Module. If no default value is present, then you must enter a value when installing the Module. Disable **Default value** if the variable should not have a default.
* **Validation** (optional): Restriction on the acceptable values for a variable. If a default value is specified, it must satisfy the constraint. Supported validation types are:
  * **Regular expression:** Value must match the specified regular expression, which is anchored on both sides during validation.
  * **Allowed values:** Value must match one of the predefined values. Press `Enter` after each value to add it to the list.

Here is an example of a string variable using regular expression validation:

| Name | Type | Description | Default value | Validation |
| --- | --- | --- | --- | --- |
| `heapSize` | **String** | Heap size for the service, specified in kilobytes (k), megabytes (m), or gigabytes (g). | `3g` | **Regular expression:** `\d+[kmg]` |

![The heap size variable uses a regular expression and a default value of 3g.](/docs/resources/apollo/managing-modules/create-module-ui-regex-variable.png)

Here is an example of a string variable using allowed values validation:

| Name | Type | Description | Default value | Validation |
| --- | --- | --- | --- | --- |
| `myNamespace` | **String** | Default namespace for all Entities | `default` | **Allowed values:** `default`, `namespace1`, `namespace2` |

![The namespace variable uses the String type, three allowed values, and a default value of default.](/docs/resources/apollo/managing-modules/create-module-ui-string-variable.png)

Select **Add variable** to save a variable.

#### Preset variables

Often, related variables need to be configured together as a group. With preset variables, you can define known variable configurations and expose them through a single intuitive control. A common use case is resource profiles, where you can create "small", "medium", and "large" presets that automatically configure resources for the target environment appropriately. For example, selecting the "small" option would automatically set CPU and memory values to smaller amounts across all relevant services.

Preset variables consist of two variable types that work together:

1. **Options:** Defines the available options, for example, `small`, `medium`, and `large`.
2. **String preset:** Maps each option to specific string values. Apollo will resolve the value of the variable based on the selected option.

When a Module with preset variables is installed, you will select a single option, and all related preset variables are automatically configured based on the selected option.

For an **Options** variable, enter the available values in **Options**, pressing `Enter` after each value. You can select a **Default value** from these options. For a **String preset** variable, select the controlling **Options variable** and enter the corresponding **Preset values**.

Here is an example of preset variables:

| Name | Type | Configuration |
| --- | --- | --- |
| `resourceProfile` | **Options** | **Options:** `small`, `medium`, `large`. **Default value:** `medium`. **Description:** `Resource profile for deployment environment`. |
| `fooServiceMemory` | **String preset** | **Options variable:** `resourceProfile`. **Preset values:** `small` → `1Gi`, `medium` → `2Gi`, `large` → `4Gi`. **Description:** `Memory for foo service`. |
| `fooServiceCpu` | **String preset** | **Options variable:** `resourceProfile`. **Preset values:** `small` → `500m`, `medium` → `1000m`, `large` → `2000m`. **Description:** `CPU for foo service`. |

![The resource profile variable offers small, medium, and large options, with medium selected as the default.](/docs/resources/apollo/managing-modules/create-module-ui-options-variable.png)

Important considerations for preset variables:

* Every **String preset** variable must reference an **Options** variable in its **Options variable** field.
* Each **String preset** mapping must include all options defined in the referenced **Options** variable.
* At installation time, users select an option from the **Options** variable, not individual values for each **String preset** variable. You cannot directly override individual **String preset** variables during installation.
* When you update the mapping of a **String preset** variable in a new Module version, the new values are propagated to existing installations automatically. For example, if you update the "small" mapping for a memory variable from "1Gi" to "1.5Gi", all installations using the "small" preset automatically get updated to use "1.5Gi" when updating to the new Module version.

### Publish the Module to Apollo

Select **Create** to publish your Module to Apollo. Save or cancel any open Entity or submodule edits before publishing.

![The success screen provides a link to view the created Module.](/docs/resources/apollo/managing-modules/create-module-ui-success.png)

#### Module versions

Once created, each Module will be automatically assigned a version. Versions start at `0.1.0` and the minor version is incremented each time you update your Module. Versions are immutable, and once created cannot be edited or deleted.

## View your Module

You can confirm that your Module was published in the **Modules** tab of the **Software Catalog**.

![The Modules tab of the Software Catalog.](/docs/resources/apollo/managing-modules/software-catalog-modules.png)

## Example: Control Plane Module

Below is an example of a complete Module configured in the interface. The Module ID is `control-plane-module`, its display name is `Control Plane Module`, and its description is `Entities required for the application control plane.`

The Module defines a string variable named `myNamespace` with a default value of `default`, and an **Options** variable named `resourceProfile` with options `small`, `medium`, and `large` and a default value of `medium`. The following **String preset** variables reference `resourceProfile`:

| Variable | small | medium | large |
| --- | --- | --- | --- |
| `backendCpu` | `500m` | `1000m` | `2000m` |
| `databaseCpu` | `250m` | `500m` | `1000m` |
| `backendMemory` | `1Gi` | `2Gi` | `4Gi` |
| `databaseMemory` | `512Mi` | `1Gi` | `2Gi` |

![The backend memory preset maps each resource profile option to a memory value.](/docs/resources/apollo/managing-modules/create-module-ui-preset-variable.png)

The Module contains the following Helm chart Entities:

| Product ID | K8s namespace | Configuration |
| --- | --- | --- |
| `com.palantir.example:backend-service` | `{{ moduleVariable.myNamespace }}` | The `2.0.0` config overrides use `backendCpu` for `resources.requests.cpu` and `backendMemory` for `resources.requests.memory` and `resources.limits.memory`. The `num-threads` setting is `100`. |
| `com.palantir.example:database-service` | `{{ moduleVariable.myNamespace }}` | The `2.0.0` config overrides use `databaseCpu` for `resources.requests.cpu` and `databaseMemory` for `resources.requests.memory` and `resources.limits.memory`. The **Secret requirements** list contains secret `my-secret` with key `api-key`. |
| `com.palantir.example:deprecated-application` | `app-namespace` | **Uninstall this Entity** is enabled. To specify a minimum uninstall version of `1.0.0` and manual unmanagement, use the [Apollo CLI workflow](/docs/apollo/managing-modules/create-module/#full-example). |

![The Module contents tree and variables table show the configured control plane Module.](/docs/resources/apollo/managing-modules/create-module-ui-contents.png)

## Edit a Module

You can edit a Module by publishing a new version of the Module. To edit the Module, navigate to the Module overview page and select **Edit Module…** from the **Actions** dropdown.

You can edit the Module's details, variables, Entities, and submodules in the interface. Select an Entity or submodule and select **Edit** to change its settings, then select **Save**. Select **Create new Release** to publish your changes to Apollo.

![The Module editor publishes changes with the Create new Release action.](/docs/resources/apollo/managing-modules/create-module-ui-edit.png)

Once the new version of the Module is published you can view it in the version selector next to the Module name.

![The Module version selector is expanded.](/docs/resources/apollo/managing-modules/module-version-dropdown.png)

You can also view the version of each Module installation in the **Module installations** table.

![The Module installations table.](/docs/resources/apollo/managing-modules/module-installations.png)

Module versions are immutable. In addition, when a new version of a Module is published, Apollo will attempt to [update existing Module installations to the latest version of the Module](/docs/apollo/managing-modules/update-module-installation/) by proposing a change request.

When creating a new version of a Module, you should consider how the changes will impact existing installations of the Module. The following sections outline best practices for evolving Modules.

### Evolving a Module: Adding a new variable

If you introduce a new Module variable, you should provide a **Default value** so that all existing installations of your Module can be seamlessly updated to the new version.

If you do not supply a **Default value**, the Module update will be blocked until users enter a value for this variable.

![View the reason that a Module update is blocked and resolve the blocked update.](/docs/resources/apollo/managing-modules/module-update-blocked-description.png)

### Evolving a Module: Deleting a variable

To delete a variable, you must remove its references from the Module definition before publishing a new version. For example, if an Entity's **Config overrides** sets `my-feature-flag` to `{{ moduleVariable.enableFeatureFlag }}`, you must remove or replace this reference when deleting `enableFeatureFlag`.

One way you can eliminate the reference is by replacing it with a hard-coded value, such as `true`. When existing installations are updated to the new version of your Module, whatever value had previously been chosen for the `enableFeatureFlag` variable will be overwritten to `true`.

Another way to eliminate this reference is to delete the reference entirely. In the **Config overrides** editor, remove the `my-feature-flag` setting.

Finally, you can replace it by referencing a different variable, as long as this other variable is defined in the Module definition. For example, replace the value with `{{ moduleVariable.enableNewFeatures }}`.

After you remove all references to the variable, you can delete the variable itself from **Module variables** using its delete action.

### Evolving a Module: Renaming a variable

There is no way to rename a variable while preserving all the values that were chosen by existing Module installations. This is because Apollo cannot differentiate between a change intended to rename one variable in a Module definition and a change intended to delete one variable and create a new one.

### Evolving a Module: Uninstalling an Entity

If you want Apollo to *uninstall* a specific Entity from every installation of your Module, you must explicitly signal this to Apollo by enabling **Uninstall this Entity** in the Entity editor. Select **Save**, then publish a new Module Release.

![The deprecated application Entity has the Uninstall this Entity control enabled.](/docs/resources/apollo/managing-modules/create-module-ui-uninstall-entity.png)

Once Module installations are updated to this version of your Module, Apollo will [uninstall the Entity](/docs/apollo/managing-entities/uninstalling-and-unmanaging-entities/) (subject to dependency constraints).

You can choose to uninstall a Product only after it has upgraded to some version, for example, when it has finished a migration or offloaded some responsibility to another service. To specify a minimum version or configure whether the Entity remains managed after uninstallation, use the [Apollo CLI workflow](/docs/apollo/managing-modules/create-module/#evolving-a-module-uninstalling-an-entity). These options are not exposed in the Entity editor.

If you remove an Entity from **Module contents** without enabling **Uninstall this Entity**, existing installations of the Entity will remain installed but will no longer be managed by this Module. This can be useful if you want to seamlessly transfer the responsibility for managing a particular Entity from one Module to another. The original Module can stop managing the Entity, allowing the new Module to take over and start managing the Entity.

### Evolving a Module: Moving an Entity from one Module to another Module

You can move an Entity from an old Module definition to a new Module definition without disrupting installations of that Entity. Entities can only be managed by one Module at a time. In the example below, we will move the `monitoring-service` Helm chart from the `core-services` Module to a new `observability` Module.

To move an Entity between Modules:

1. **Delete the Entity from the old Module definition:** In the `core-services` Module editor, select `monitoring-service` in **Module contents**, then select **Delete** and publish a new Release. Do not enable **Uninstall this Entity**. When installations of this old Module are updated, the Entity will remain installed, but no longer managed by this Module.
2. **Add the Entity to the new Module:** In the `observability` Module editor, use **Add Product** to add `com.palantir.example:monitoring-service`. Set **K8s namespace** to `{{ moduleVariable.k8sNamespace }}` and define the `k8sNamespace` string variable in **Module variables**. You may need to carry over any variables that were referenced by this Entity. Save the Entity and publish a new Release.
3. **Update old Module installation:** Update installations of the old Module so that it relinquishes control over the Entity.
4. **Update new Module installation:** Once the Entity is no longer managed by any Module, your new Module can now take it over. Update the installations of the new Module, which will start managing the Entity. You will need to provide values for any newly added variables, such as `k8sNamespace` in the example above. There should be zero diff.

The result is that zero Plans are issued for the Entity, and it remains installed throughout the entire process.

### Evolving a Module: Managing config overrides with Modules

Modules provide a way to manage [config overrides](/docs/apollo/managing-entities/set-config-overrides/#setting-config-overrides) for Entities in Apollo across multiple Environments. When you define an Entity in a Module, you can specify config overrides for the Entity in the **Config overrides** editor. You can use [variables](#variables) to add flexibility to the config overrides of an Entity. For example, an Entity in a Module that defines a variable `enableFeatureFlag` can set `my-feature-flag` to `{{ moduleVariable.enableFeatureFlag }}` in its config overrides.

When installing the Module, you will be prompted to provide a value for the variable. You can also decide to use the default if specified in the Module definition.

The **Sync with existing Entity config overrides** field on an Entity (see [Entity configuration options](#entities)) controls how Apollo handles existing Entity config overrides when installing a Module onto an existing Environment or updating an existing Module installation. With all options, when adding a new Entity, Apollo will add the config overrides specified in the Module definition regardless. The field supports the following values:

* **Enabled:** Updates to existing Entities will use the config overrides specified in the Module definition, overwriting any existing config overrides on the Entity. This allows you to reduce config overrides divergence across Environments where the Module is installed. You should use variables to handle cases where specific values in the config overrides are expected to be different across Environments.
* **Merge:** Combines Module and Entity configuration across [Product versions](#merging-configuration-for-multiple-product-versions). Module settings overwrite matching Entity settings; other Entity settings are preserved in the retained version blocks. Users cannot introduce changes that conflict with Module-controlled settings. Use `{{ unset }}` to remove a setting and prevent users from setting it. Only removing a setting from the Module leaves its existing Entity value in place and allows users to edit it.
* **Disabled:** Updates to existing Entities will always keep the Entity's config overrides instead of using the config overrides specified in the Module definition. New Module installations that start managing an existing Entity will also leave the Entity's config overrides untouched.

#### Example of Enabled, Merge, and Disabled values

The following example illustrates the behavior of each option. Given an existing Entity config with the following values under `3.0.0` → `overrides` → `conf`, and the corresponding config in the Module's **Config overrides** editor:

| Key | Existing Entity config | Module config |
| --- | --- | --- |
| `key1` | `a` | `x` |
| `key2` | `b` | Not specified |
| `key3` | `c` | `"{{ unset }}"` |
| `key4` | Not specified | `d` |

The resulting config for each strategy would be:

| Key | Merge | Enabled | Disabled |
| --- | --- | --- | --- |
| `key1` | `x` | `x` | `a` |
| `key2` | `b` | Removed | `b` |
| `key3` | Removed | Removed | `c` |
| `key4` | `d` | `d` | Not specified |

With **Merge**, `key1` is overridden by the Module, `key2` is untouched from the Entity, `key3` is removed entirely, and `key4` is added by the Module. With **Enabled**, the Entity config is replaced entirely by the Module definition, minus any `{{ unset }}` keys. With **Disabled**, the Entity config is left entirely unchanged.

#### Merging configuration for multiple Product versions

With **Merge**, Apollo includes every version block supplied by the Module. Each block covers a range of Product versions, so older Releases can keep compatible settings while newer Releases use newer settings. Settings from newer blocks are never copied into older blocks.

For example, an Entity has a `0.1.0` block with `requestTimeoutSeconds: 30` and `workerThreads: 8`. The Module's **Config overrides** editor contains the following version blocks:

| Version block | Settings under `overrides` |
| --- | --- |
| `0.2.0` | `requestTimeoutSeconds: 45` and `enableNewProtocol: true` |
| `0.1.0` | `requestTimeoutSeconds: 45` |

After the update, the Entity has:

| Version block | `requestTimeoutSeconds` | `workerThreads` | `enableNewProtocol` |
| --- | --- | --- | --- |
| `0.2.0` | `45` | `8` | `true` |
| `0.1.0` | `45` | `8` | Not specified |

Product Releases from `0.1.0` up to, but excluding, `0.2.0` use the `0.1.0` block. For example, Release `0.1.5` keeps `workerThreads: 8` without receiving `enableNewProtocol`. Releases from `0.2.0` onward within `0.x` use the `0.2.0` block. Release `1.0.0` starts a new major version and requires its own configuration block; configuration does not carry across major versions.

To stop supporting older Releases, raise the Module's lowest configuration version within that major version. For example, removing `0.1.0` from this Module leaves `0.2.0` as the minimum, so Apollo removes the Entity's `0.1.0` block. Keep the lower block while those Releases still need to run.

#### Example of removing a key from the Module definition

If you then updated the [Module config example above](#example-of-enabled-merge-and-disabled-values) to *remove* `key1` from the **Config overrides** editor, the resulting config would be:

| Key | Merge | Enabled | Disabled |
| --- | --- | --- | --- |
| `key1` | `x` | Removed | `a` |
| `key2` | `b` | Removed | `b` |
| `key3` | Removed | Removed | `c` |
| `key4` | `d` | `d` | Not specified |

With **Merge**, the resulting config would be unchanged, since removing a key from the Module definition will not remove it from the Entity config. Similarly, with **Disabled**, the Entity config remains unchanged from the original. With **Enabled**, the resulting config would remove `key1` entirely, since config is always synced exactly.

#### Install-only config overrides

When using **Merge** for **Sync with existing Entity config overrides**, you can set **Install config overrides** under **Advanced settings** to specify config overrides that will only be applied when an Entity is first installed. After creation, these keys become Entity-owned and are never updated by the Module. This is useful for providing defaults for config values that Environments may need to diverge on.

On first install, Apollo applies both **Config overrides** and **Install config overrides**. On subsequent Module updates, only **Config overrides** are applied; **Install config overrides** keys are not modified. New keys added to **Install config overrides** in later Module versions only take effect on future first-time installations. For instance, in the example Helm chart Entity below, Apollo will always sync the value of `feature-flag` to all installations of the Module when it gets updated. The `resources` config will only be synced once when the Entity is first installed by the Module, and after that the `resources` field will never be updated and users can update the memory and CPU values as needed.

| Field | Example value |
| --- | --- |
| **Product ID** | `com.palantir.example:database-service` |
| **K8s namespace** | `{{ moduleVariable.myNamespace }}` |
| **Sync with existing Entity config overrides** | **Merge** |
| **Config overrides** | Version `2.0.0`, with `feature-flag: enabled` under `overrides`. |
| **Install config overrides** | Version `2.0.0`, with `resources.requests.cpu: 8` and `resources.requests.memory: 4Gi` under `overrides`. |

![The Helm chart Entity has a Module-controlled feature flag and install-only resource configuration.](/docs/resources/apollo/managing-modules/create-module-ui-install-config.png)

### Pausing Module updates

You can temporarily pause a Module installation to stop all Module updates and freely edit Module-owned Entity config overrides. This is intended as a temporary break-glass mechanism for situations where you need to make urgent configuration changes without waiting for a Module update.

When you pause a Module installation:

* Apollo cancels any open Module update change requests.
* Apollo prevents new Module update change requests from being created.
* You can edit config override keys that are normally controlled by the Module.

To pause updates for a Module installation, navigate to the **Installations** tab on the Module page or the **Modules** tab on the Environment page and select the **Pause Module updates** option from the dropdown accessible when you select the ellipsis icon:

![The pause module updates action is available from the Module installation dropdown menu.](/docs/resources/apollo/managing-modules/pause-module-updates.png)

To resume normal Module updates, re-enable updates for the Module installation. Apollo will open a change request to update the Module to the latest version, which reconciles any configuration divergence introduced while Module updates were paused. Until this change request merges, the Module installation will show as **Resuming Updates**.

## Delete a Module

:::callout{theme="warning"}
You can only delete a Module if there are no remaining installations of the Module. You must [uninstall the Module](/docs/apollo/managing-modules/install-module/#uninstalling-a-module) from all installations before you can delete it.
:::

To delete a Module, you can navigate to the Module page and select **Delete Module…** from the **Actions** dropdown.

![The delete Module selection.](/docs/resources/apollo/managing-modules/delete-module.png)

This will remove the Module from the Software Catalog.
