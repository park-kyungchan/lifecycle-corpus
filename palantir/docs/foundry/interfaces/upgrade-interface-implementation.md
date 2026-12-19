---
title: "Documentation | Interfaces > Upgrade an interface implementation"
source_url: "https://www.palantir.com/docs/foundry/interfaces/upgrade-interface-implementation/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Upgrade an interface implementation

:::callout{theme="neutral" title="Beta"}
Interface schema migrations are in the [beta](/docs/foundry/platform-overview/development-life-cycle/) phase of development and may not be available on your enrollment. Functionality may change during active development. Contact Palantir Support to request access to interface schema migrations.
:::

Interfaces evolve as an organization's needs change. When an interface owner makes a breaking change to an interface, such as adding a new required property, they can publish an **interface schema migration** along with the change. Implementing object types then do not need to be updated in the same Ontology update. Every object type that implements the interface receives the migration and should be upgraded before the migration's deadline to keep implementing the interface.

This page explains how to upgrade an object type that implements an interface with a published schema migration.

<!-- TODO: Link to the documentation for authoring interface schema migrations once it is available. -->

## Changes that require an upgrade

An object type requires an upgrade when an interface it implements publishes a migration with one or more of the following changes:

| Change | Required action |
|---|---|
| New required property | Map the new required interface property to a property on your object type. |
| New required link type constraint | Choose a link type on your object type that satisfies the [link type constraint](/docs/foundry/interfaces/interface-link-types-overview/). |
| New required action type constraint | Choose an action type on your object type that satisfies the [action type constraint](/docs/foundry/interfaces/interface-action-type-constraints/). |
| Interface replacement | Move your object type's implementation from the replaced interface to its replacement interface. Existing property, link type, and action type implementations carry over according to the mappings defined by the interface owner. |

## Identify object types that require an upgrade

When an object type has outstanding migrations, an **Interface schema migration required** card appears on the object type's **Overview** page and **Interfaces** tab in Ontology Manager. The card shows the interface that published the breaking change, the date by which to adopt the migration, and the number of days remaining.

<img src="./media/upgrade-migration-card.png" alt="The migration card on the overview page of an object type that implements an interface with a published schema migration." width="800" />

## Upgrade an object type

Follow the steps below to upgrade an object type with outstanding interface schema migrations.

### 1. Open the migration assistant

Navigate to the object type in Ontology Manager. On the migration card, select **Start migration** if the migrations come from a single interface, or **Review updates** if they come from multiple interfaces.

### 2. View the migration

The **Overview** step summarizes what is changing, along with the migration's description, deadline, [enforcement policy](#migration-deadlines), and author. If migrations come from multiple interfaces, select **View migrations** next to an interface to review its property changes, link type changes, action type changes, and interface replacements. Then, select **Next**.

<img src="./media/upgrade-assistant-overview.png" alt="The overview step of the migration assistant." width="800" />

### 3. Map the constraints

Map each new required constraint to your object type. You must map every required constraint to continue.

* **Property mapping:** Appears if any migration adds a new required property. Map each required interface property to an existing property on your object type, or create a new property backed by a column from the object type's datasource.
* **Link type mapping:** Appears if any migration adds a new required link type constraint. Choose a link type on your object type that satisfies each constraint.
* **Action type mapping:** Appears if any migration adds a new required action type constraint. Choose an action type on your object type that satisfies each constraint.

<img src="./media/upgrade-assistant-property-mapping.png" alt="The property mapping step of the migration assistant." width="800" />

### 4. Review and apply the migration

The **Review** step summarizes the combined property, link type, and action type changes.

<img src="./media/upgrade-assistant-review.png" alt="The review step of the migration assistant." width="800" />

Select **Apply migration** to apply the changes to your working state, then save your changes to update the Ontology.

## Migration deadlines

Each migration has a deadline set by the interface owner, either a number of days after the migration is installed or a fixed date.

What happens to object types that have not been upgraded by the deadline depends on the migration's enforcement policy. The policy is determined by the changes in the migration, and the **Overview** step of the migration assistant displays it.

* **Extend deadline:** The deadline is extended by 7 days. This repeats until every object type adopts the migration. Migrations that add a new required property, link type constraint, or action type constraint use this policy.
* **Auto-implement:** The migration is applied automatically to object types that have not adopted it. If the migration cannot be applied to an object type, its deadline is extended by 7 days. This policy is reserved for migrations that can be applied without any input from the object type owner. Currently, only interface replacements use it.

## Migrations in Marketplace installations

If an interface is distributed through [Marketplace](/docs/foundry/marketplace/overview/), its schema migrations are distributed with the product. When an installation is upgraded to a product version that contains a migration, implementing object types in that Ontology receive the migration. Migrations with a deadline set as a number of days give each installation its own grace period, counted from when that installation receives the migration. This means installations that upgrade at different times have different deadlines.

## Permissions

You must have permission to edit the object type to upgrade it. Without edit permission, you can view the migration card and migration details, but you cannot select **Start migration**, **Review updates**, or **Apply migration**.
