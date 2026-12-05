Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl and palantir/index/routes.jsonl; do not edit it by hand.

# Language: data (`language-data`) (part 1 of 2)

How the Ontology names what exists: object types, their properties, the link types between them and the interfaces that several object types share.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`.

Part 1 of 2, listed in palantir/maps/cells/language-data.md; next palantir/maps/cells/language-data-02.md.

## `language-data.api-names`: Which rules must the API name of an object type, a property or a link type satisfy?

- decides: palantir/docs/foundry/object-link-types/create-link-type.md:107-114 · docs copy, copied 2026-11-28 · § Define link type names
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:263-268 · docs copy, copied 2026-11-28 · § Naming guidelines
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:272-277 · docs copy, copied 2026-11-28 · § Naming guidelines
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:320-334 · docs copy, copied 2026-11-28 · § API name

## `language-data.array-reducer`: Should an array property be reduced to one value, to display it or to fill a single-valued interface property, and what does that lose?

- decides: palantir/docs/foundry/object-link-types/property-reducers.md:15-17 · docs copy, copied 2026-11-28 · § Property reducers \[Beta]
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:21-27 · docs copy, copied 2026-11-28 · § When to use property reducers
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:45-61 · docs copy, copied 2026-11-28 · § Unsupported base types
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:118-118 · docs copy, copied 2026-11-28 · § Configure multiple reducers
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:149-151 · docs copy, copied 2026-11-28 · § Example: Render the most recent equipment maintenance date through an interface implementation
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:188-189 · docs copy, copied 2026-11-28 · § Limitations and considerations
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:189-189 · docs copy, copied 2026-11-28 · § Limitations and considerations
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:193-195 · docs copy, copied 2026-11-28 · § Can I change or remove a reducer after configuration?
- decides: palantir/docs/foundry/object-link-types/property-reducers.md:197-199 · docs copy, copied 2026-11-28 · § What happens if multiple items tie for the reducer criteria?
- also: palantir/docs/foundry/object-link-types/property-reducers.md:166-184 · docs copy, copied 2026-11-28 · § Combine property reducers with struct main fields
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:282-282 · docs copy, copied 2026-11-28 · § Select properties
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:394-394 · docs copy, copied 2026-11-28 · § Apply property modifiers
- also: palantir/docs/foundry/ontology/derived-properties-reference.md:61-61 · docs copy, copied 2026-11-28 · § Collection behavior

## `language-data.backing-datasource`: Which datasource may back an object type, may one datasource back several types, and may a type have none?

- decides: palantir/docs/foundry/object-link-types/create-object-type.md:44-48 · docs copy, copied 2026-11-28 · § Choosing a backing datasource
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:56-63 · docs copy, copied 2026-11-28 · § Create an object type without a backing datasource
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:187-191 · docs copy, copied 2026-11-28 · § Add a backing datasource to a new object type
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:338-340 · docs copy, copied 2026-11-28 · § Error: `Phonograph2:DatasetAndBranchAlreadyRegistered`
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:105-107 · docs copy, copied 2026-11-28 · § Change a backing datasource
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:145-149 · docs copy, copied 2026-11-28 · § Deleting the backing dataset
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:25-27 · docs copy, copied 2026-11-28 · § Ontology permissions
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:48-48 · docs copy, copied 2026-11-28 · § Viewing object types and objects
- also: palantir/docs/foundry/object-link-types/object-types-overview.md:21-21 · docs copy, copied 2026-11-28 · § Object types
- also: palantir/docs/foundry/superrepo/faq.md:41-43 · docs copy, copied 2026-11-28 · § How do I back my object type with a stream?

## `language-data.base-types`: Which base types may a property have, which may be arrays, and what does a complex base type require?

- decides: palantir/docs/foundry/action-types/scale-property-limits.md:41-41 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:34-35 · docs copy, copied 2026-12-05 · § Property type restrictions
- decides: palantir/docs/foundry/object-link-types/base-types.md:13-13 · docs copy, copied 2026-11-28 · § Base types
- decides: palantir/docs/foundry/object-link-types/base-types.md:27-27 · docs copy, copied 2026-11-28 · § Base types
- decides: palantir/docs/foundry/object-link-types/base-types.md:65-69 · docs copy, copied 2026-11-28 · § Configure media reference properties
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:83-83 · docs copy, copied 2026-11-28 · § Create properties for the object type
- decides: palantir/docs/foundry/object-link-types/properties-overview.md:30-30 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/object-link-types/property-metadata.md:33-45 · docs copy, copied 2026-11-28 · § Property base types with limited support
- decides: palantir/docs/foundry/object-link-types/property-metadata.md:35-40 · docs copy, copied 2026-11-28 · § Property base types with limited support

## `language-data.derived-aggregation`: Which aggregations and expressions may a derived property use, and when must it aggregate rather than select a linked value?

- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:15-15 · docs copy, copied 2026-11-28 · § Aggregations
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:19-32 · docs copy, copied 2026-11-28 · § Aggregations
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:40-48 · docs copy, copied 2026-11-28 · § Result type widening
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:54-54 · docs copy, copied 2026-11-28 · § Collection behavior
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:55-55 · docs copy, copied 2026-11-28 · § Collection behavior
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:58-59 · docs copy, copied 2026-11-28 · § Collection behavior
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:69-69 · docs copy, copied 2026-11-28 · § Expressions
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:71-73 · docs copy, copied 2026-11-28 · § Expressions
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:100-107 · docs copy, copied 2026-11-28 · § Choose to select or aggregate

## `language-data.derived-cost`: When does a derived property cost too much at query time, and how is it loaded?

- decides: palantir/docs/foundry/object-link-types/derived-properties.md:101-101 · docs copy, copied 2026-11-28 · § Multi-hop derived properties
- decides: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:340-357 · docs copy, copied 2026-11-20 · § Select ontology-defined derived properties
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:117-117 · docs copy, copied 2026-11-28 · § Compare derived properties to native properties
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:127-127 · docs copy, copied 2026-11-28 · § Scale and performance by aggregation
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:129-130 · docs copy, copied 2026-11-28 · § Scale and performance by aggregation
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:143-143 · docs copy, copied 2026-11-28 · § Scale and performance by aggregation
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:145-145 · docs copy, copied 2026-11-28 · § Scale and performance by aggregation
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:64-69 · docs copy, copied 2026-11-20 · § Performance considerations
- also: palantir/docs/foundry/functions/types-reference.md:1084-1084 · docs copy, copied 2026-11-28 · § Properties loaded for object parameters
- also: palantir/docs/foundry/ontology-sdk/python-osdk.md:335-337 · docs copy, copied 2026-11-28 · § Select ontology-defined derived properties
- also: palantir/docs/foundry/ontology/derived-properties.md:82-86 · docs copy, copied 2026-11-20

## `language-data.derived-limits`: What can a derived property not be or do: a key, required, edited, nested, or more than three link traversals?

- decides: palantir/docs/foundry/object-link-types/derived-properties.md:39-43 · docs copy, copied 2026-11-28 · § 4. Select a link type
- decides: palantir/docs/foundry/object-link-types/derived-properties.md:49-61 · docs copy, copied 2026-11-28 · § 5. Configure an aggregation
- decides: palantir/docs/foundry/object-link-types/derived-properties.md:76-82 · docs copy, copied 2026-11-28 · § 7. Configure a collection limit
- decides: palantir/docs/foundry/object-link-types/derived-properties.md:103-103 · docs copy, copied 2026-11-28 · § Multi-hop derived properties
- decides: palantir/docs/foundry/object-link-types/derived-properties.md:113-113 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:17-17 · docs copy, copied 2026-11-28 · § Aggregations
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:65-65 · docs copy, copied 2026-11-28 · § Type limitations for aggregations
- decides: palantir/docs/foundry/ontology/derived-properties-reference.md:113-123 · docs copy, copied 2026-11-28 · § Compare derived properties to native properties
- decides: palantir/docs/foundry/ontology/derived-properties.md:17-23 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/derived-properties.md:54-54 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/derived-properties.md:104-112 · docs copy, copied 2026-11-20 · § All derived properties
- decides: palantir/docs/foundry/ontology/derived-properties.md:114-123 · docs copy, copied 2026-11-20 · § Ontology-defined derived properties

## `language-data.derived-or-stored`: Should a value be stored on the object by a pipeline or derived at query time from properties and links?

- decides: palantir/docs/foundry/object-link-types/derived-properties.md:15-15 · docs copy, copied 2026-11-28 · § Configure derived properties
- decides: palantir/docs/foundry/ontology/derived-properties.md:13-15 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:28-33 · docs copy, copied 2026-11-20 · § Pre-computed vs. dynamically derived values
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:121-123 · talk transcript, devcon5 · § [17:50-19:33] Derived properties · confirmed by palantir/docs/foundry/ontology/derived-properties.md

## `language-data.derived-where`: Should a derived property be defined once in the Ontology or at run time by each consumer?

- decides: palantir/docs/foundry/ontology/derived-properties.md:25-47 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:136-138 · docs copy, copied 2026-11-28 · § Derived properties

## `language-data.edit-only`: Should a property that only users fill be an edit-only property, and what must such a property be permissioned to?

- decides: palantir/docs/foundry/object-link-types/edit-only-properties.md:11-14 · docs copy, copied 2026-11-28 · § Edit-only properties
- decides: palantir/docs/foundry/object-link-types/edit-only-properties.md:18-22 · docs copy, copied 2026-11-28 · § Summary of edit-only properties
- also: palantir/docs/foundry/object-link-types/edit-only-properties.md:34-42 · docs copy, copied 2026-11-28 · § Mapping edit-only properties to dataset columns

## `language-data.entity-history`: Should an entity's history live on its object type or in a linked object type of its own?

- decides: palantir/docs/foundry/machinery/connect-data.md:31-31 · docs copy, copied 2026-11-28 · § Process objects
- decides: palantir/docs/foundry/machinery/connect-data.md:37-48 · docs copy, copied 2026-11-28 · § Log objects
- decides: palantir/docs/foundry/machinery/connect-data.md:74-78 · docs copy, copied 2026-11-28 · § Log objects
- decides: palantir/docs/foundry/machinery/core-concepts.md:39-41 · docs copy, copied 2026-11-28 · § Process log
- decides: palantir/docs/foundry/machinery/process-mining.md:25-25 · docs copy, copied 2026-11-28 · § Settings
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:438-452 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:463-496 · docs copy, copied 2026-11-20 · § Problems
- also: palantir/docs/foundry/machinery/connect-data.md:59-61 · docs copy, copied 2026-11-28 · § Log objects
- also: palantir/docs/foundry/machinery/core-concepts.md:37-37 · docs copy, copied 2026-11-28 · § Process log
- also: palantir/docs/foundry/machinery/core-concepts.md:43-43 · docs copy, copied 2026-11-28 · § Process log

## `language-data.ids`: Which IDs and fields must an object type and its properties have, and may an ID change once applications use it?

- decides: palantir/docs/foundry/object-link-types/create-object-type.md:155-158 · docs copy, copied 2026-11-28 · § Add metadata for a new object type
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:283-300 · docs copy, copied 2026-11-28 · § Mandatory object type fields
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:302-318 · docs copy, copied 2026-11-28 · § Valid ID checklist
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:125-127 · docs copy, copied 2026-11-28 · § Edit an object type’s metadata
- decides: palantir/docs/foundry/object-link-types/object-type-metadata.md:11-14 · docs copy, copied 2026-11-28 · § Metadata reference

## `language-data.interface`: What is an interface, and how does it differ from an object type?

- decides: palantir/docs/foundry/interfaces/interface-overview.md:32-34 · docs copy · § Differences between interfaces and object types
- decides: palantir/docs/foundry/ontology/core-concepts.md:83-83 · docs copy · § Interfaces
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:261-264 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/interfaces/implement-interface.md:13-16 · docs copy, copied 2026-11-28 · § Implement an interface
- also: palantir/docs/foundry/interfaces/implement-interface.md:18-18 · docs copy, copied 2026-11-28 · § Implement an interface
- also: palantir/docs/foundry/interfaces/interface-overview.md:14-18 · docs copy · § Interfaces
- also: palantir/docs/foundry/interfaces/interface-overview.md:26-26 · docs copy · § Interface features
- also: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:377-379 · docs copy, copied 2026-11-28 · § Entry points to create objects on your Gaia map
- also: palantir/docs/foundry/ontology/ontology-structural-guidance.md:144-151 · docs copy, copied 2026-11-20 · § When to use interfaces
- also: palantir/docs/foundry/ontology/overview.md:31-31 · docs copy · § Interfaces
- said (latest): palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:40-40 · talk transcript, devcon6 · § [00:00-00:22] Interfaces concept and previous limits · confirmed by palantir/docs/foundry/ontology/core-concepts.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:81-81 · talk transcript, devcon5 · § [07:26-11:25] Interfaces · confirmed by palantir/docs/foundry/ontology/core-concepts.md

## `language-data.interface-change`: How may an interface's definition change once object types implement it and applications consume it?

- decides: palantir/docs/foundry/interfaces/edit-interface-definition.md:11-14 · docs copy, copied 2026-11-28 · § Edit an interface definition
- decides: palantir/docs/foundry/interfaces/edit-interface-definition.md:12-12 · docs copy, copied 2026-11-28 · § Edit an interface definition
- decides: palantir/docs/foundry/interfaces/edit-interface-definition.md:13-13 · docs copy, copied 2026-11-28 · § Edit an interface definition
- decides: palantir/docs/foundry/interfaces/edit-interface-definition.md:30-32 · docs copy, copied 2026-11-28 · § Add new properties
- also: palantir/docs/foundry/interfaces/create-interface.md:29-29 · docs copy, copied 2026-11-28 · § Create an interface

## `language-data.interface-design`: What should an interface capture, and should a shared shape be an interface rather than a type hierarchy?

- decides: palantir/docs/foundry/interfaces/create-interface.md:25-25 · docs copy, copied 2026-11-28 · § Create an interface
- decides: palantir/docs/foundry/interfaces/interface-overview.md:24-24 · docs copy · § Interface features
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:229-236 · docs copy, copied 2026-11-20 · § 4. Composition over deep hierarchies
- decides: palantir/docs/foundry/ontology/ontology-best-practices.md:265-279 · docs copy, copied 2026-11-20 · § Impact of anti-patterns
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:140-142 · docs copy, copied 2026-11-20 · § Best practices
- also: palantir/docs/foundry/object-link-types/property-reducers.md:130-130 · docs copy, copied 2026-11-28 · § Use property reducers with interfaces
- also: palantir/docs/foundry/object-link-types/struct-main-fields.md:58-68 · docs copy, copied 2026-12-05 · § Use struct fields with interfaces
- also: palantir/docs/foundry/ontology/ontology-best-practices.md:122-146 · docs copy, copied 2026-11-20 · § Example
- also: palantir/docs/foundry/ontology/ontology-best-practices.md:238-263 · docs copy, copied 2026-11-20 · § Example
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:73-73 · talk transcript, devcon5 · § [03:04-07:26] Four Ontology design principles · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:83-83 · talk transcript, devcon5 · § [07:26-11:25] Interfaces · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:89-89 · talk transcript, devcon5 · § [07:26-11:25] Interfaces · not documented yet
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:91-91 · talk transcript, devcon5 · § [07:26-11:25] Interfaces · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:95-97 · talk transcript, devcon5 · § [11:25-12:32] Producer Extends, Consumer Super with interfaces and OSDK · confirmed by palantir/docs/foundry/interfaces/interface-overview.md

## `language-data.interface-extension`: May an interface extend other interfaces, and what does an extending interface inherit and oblige its implementers to satisfy?

- decides: palantir/docs/foundry/interfaces/extend-interface.md:11-11 · docs copy, copied 2026-11-28 · § Extend an interface
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:81-81 · docs copy, copied 2026-11-28 · § Interface extensions
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:83-83 · docs copy, copied 2026-11-28 · § Interface extensions
- also: palantir/docs/foundry/interfaces/extend-interface.md:31-31 · docs copy, copied 2026-11-28 · § Extend an interface

## `language-data.interface-implementation`: Which of an interface's properties, links and action constraints should be required, and what must an implementing object type map for each?

- decides: palantir/docs/foundry/interfaces/create-interface.md:29-29 · docs copy, copied 2026-11-28 · § Create an interface
- decides: palantir/docs/foundry/interfaces/create-interface.md:48-48 · docs copy, copied 2026-11-28 · § Create interface link types (optional)
- decides: palantir/docs/foundry/interfaces/create-interface.md:62-62 · docs copy, copied 2026-11-28 · § Create interface action type constraints (optional)
- decides: palantir/docs/foundry/interfaces/implement-interface.md:11-11 · docs copy, copied 2026-11-28 · § Implement an interface
- decides: palantir/docs/foundry/interfaces/implement-interface.md:44-44 · docs copy, copied 2026-11-28 · § 2. Map local properties
- decides: palantir/docs/foundry/interfaces/implement-interface.md:50-50 · docs copy, copied 2026-11-28 · § 3. Map link type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:37-37 · docs copy, copied 2026-11-28 · § Action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:87-87 · docs copy, copied 2026-11-28 · § Choosing required vs. optional constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:89-89 · docs copy, copied 2026-11-28 · § Choosing required vs. optional constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:91-91 · docs copy, copied 2026-11-28 · § Choosing required vs. optional constraints
- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:19-19 · docs copy, copied 2026-11-28 · § Link type constraints
- also: palantir/docs/foundry/interfaces/implement-interface.md:86-86 · docs copy, copied 2026-11-28 · § 3. Map local properties

## `language-data.interface-link`: Should an interface's link type constraint target an interface or an object type, and with which cardinality?

- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:11-11 · docs copy, copied 2026-11-28 · § Interface link type constraints
- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:28-28 · docs copy, copied 2026-11-28 · § Link target: Interface
- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:34-34 · docs copy, copied 2026-11-28 · § Link target: Object type
- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:40-40 · docs copy, copied 2026-11-28 · § Cardinality
- decides: palantir/docs/foundry/interfaces/interface-link-types-overview.md:42-42 · docs copy, copied 2026-11-28 · § Cardinality
- also: palantir/docs/foundry/interfaces/interface-link-types-overview.md:30-30 · docs copy, copied 2026-11-28 · § Link target: Interface

## `language-data.interface-searchable`: Should an interface be searchable, and how many object types may implement a searchable or a non-searchable interface?

- decides: palantir/docs/foundry/interfaces/interface-metadata.md:19-19 · docs copy, copied 2026-11-28 · § Metadata reference

## `language-data.interface-unsupported`: Should an interface be defined where a tool does not yet support interfaces?

- decides: palantir/docs/foundry/interfaces/implement-interface.md:96-98 · docs copy, copied 2026-11-28 · § 4. Review implemented interfaces
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:93-95 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:101-107 · docs copy, copied 2026-11-28 · § Current levels of support
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:184-199 · docs copy, copied 2026-11-20 · § Platform considerations
- also: palantir/docs/foundry/functions/types-reference.md:1168-1170 · docs copy, copied 2026-11-28 · § Interface
- also: palantir/docs/foundry/interfaces/interface-overview.md:48-63 · docs copy · § Current levels of support
- said (latest): palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:44-44 · talk transcript, devcon6 · § [00:22-00:47] Interfaces in Workshop · confirmed by palantir/docs/foundry/interfaces/interface-overview.md
- said: palantir/talks/devcon6/devcon6-16--QAUe2SoJFs.md:48-48 · talk transcript, devcon6 · § [00:47-01:03] Wider platform support · not documented yet

## `language-data.keys`: Which keys must an object type have, and what must its primary key be so that edits and links survive a build?

- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:57-57 · docs copy, copied 2026-11-28 · § “Modify” actions on interfaces
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:97-97 · docs copy, copied 2026-11-28 · § Supported properties
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:19-25 · docs copy, copied 2026-12-05 · § Primary keys and uniqueness
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:63-63 · docs copy, copied 2026-11-28 · § Create an object type without a backing datasource
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:81-81 · docs copy, copied 2026-11-28 · § Create properties for the object type
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:89-94 · docs copy, copied 2026-11-28 · § Configure the primary key and title key
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:100-103 · docs copy, copied 2026-11-28 · § Configure the primary key and title key
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:239-242 · docs copy, copied 2026-11-28 · § Configure the primary key and title key
- decides: palantir/docs/foundry/object-link-types/properties-overview.md:23-26 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/object-link-types/properties-overview.md:27-29 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/object-link-types/property-metadata.md:19-21 · docs copy, copied 2026-11-28 · § Metadata reference
- also: palantir/docs/foundry/functions/object-identifiers.md:61-61 · docs copy, copied 2026-11-28 · § Checking for equality

## `language-data.link-backing`: Should a link be direct or object-backed, with an object that holds the relationship's own properties?

- decides: palantir/docs/foundry/object-link-types/create-link-type.md:130-132 · docs copy, copied 2026-11-28 · § Object-backed links
- decides: palantir/docs/foundry/object-link-types/create-link-type.md:136-155 · docs copy, copied 2026-11-28 · § Prerequisites for creating an object-backed link type
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:204-219 · docs copy, copied 2026-11-20 · § Best practices
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:244-255 · docs copy, copied 2026-11-20 · § Impact of incorrect link design
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:252-258 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/object-link-types/create-link-type.md:157-167 · docs copy, copied 2026-11-28 · § Convert existing links to object-backed link types
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:143-143 · talk transcript, devcon5 · § [23:08-24:22] Object-backed link types · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:145-145 · talk transcript, devcon5 · § [23:08-24:22] Object-backed link types · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md

## `language-data.link-storage`: Which datasource backs a link type of each cardinality, and which link types can users edit?

- decides: palantir/docs/foundry/object-link-types/create-link-type.md:42-44 · docs copy, copied 2026-11-28 · § Choose the relationship type
- decides: palantir/docs/foundry/object-link-types/create-link-type.md:60-62 · docs copy, copied 2026-11-28 · § Foreign key relationship type
- decides: palantir/docs/foundry/object-link-types/create-link-type.md:81-90 · docs copy, copied 2026-11-28 · § Join table dataset relationship type
- decides: palantir/docs/foundry/object-link-types/create-link-type.md:175-177 · docs copy, copied 2026-11-28 · § Error: `Phonograph2:DatasetAndBranchAlreadyRegistered`
- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:81-83 · docs copy, copied 2026-11-28 · § Change a backing datasource
- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:93-95 · docs copy, copied 2026-11-28 · § Edit a link type’s metadata
- decides: palantir/docs/foundry/object-link-types/link-type-metadata.md:18-20 · docs copy, copied 2026-11-28 · § Metadata reference
- also: palantir/docs/foundry/object-link-types/link-types-overview.md:29-31 · docs copy, copied 2026-11-28 · § Directionality

## `language-data.link-type`: What is a link type, and which cardinalities can a link between two object types have?

- decides: palantir/docs/foundry/object-link-types/create-link-type.md:46-51 · docs copy, copied 2026-11-28 · § Choose the relationship type
- decides: palantir/docs/foundry/object-link-types/create-link-type.md:105-105 · docs copy, copied 2026-11-28 · § Define link type names
- decides: palantir/docs/foundry/object-link-types/link-type-metadata.md:17-17 · docs copy, copied 2026-11-28 · § Metadata reference
- decides: palantir/docs/foundry/object-link-types/link-types-overview.md:11-17 · docs copy, copied 2026-11-28 · § Link types
- decides: palantir/docs/foundry/object-link-types/link-types-overview.md:19-19 · docs copy, copied 2026-11-28 · § Link types
- decides: palantir/docs/foundry/object-link-types/link-types-overview.md:23-27 · docs copy, copied 2026-11-28 · § Directionality
- decides: palantir/docs/foundry/object-link-types/link-types-overview.md:27-27 · docs copy, copied 2026-11-28 · § Directionality
- decides: palantir/docs/foundry/ontology/core-concepts.md:59-59 · docs copy · § Link type
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:118-118 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/object-link-types/link-type-metadata.md:21-24 · docs copy, copied 2026-11-28 · § Metadata reference
- also: palantir/docs/foundry/ontology-sdk/typescript-osdk.md:607-610 · docs copy, copied 2026-11-20 · § Snapshots in functions and actions

## `language-data.multi-datasource`: Should an object type take its columns from several datasources, and what limits such an object type?

- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:90-92 · docs copy, copied 2026-11-28 · § Multi-data source object types
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:11-11 · docs copy, copied 2026-11-28 · § Multi-datasource object types (MDOs)
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:20-22 · docs copy, copied 2026-11-28 · § Types of multi-datasource object types (MDOs)
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:58-58 · docs copy, copied 2026-11-28 · § Is property multiplicity supported?
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:62-62 · docs copy, copied 2026-11-28 · § Can a property corresponding to a restricted view policy be mapped to multiple restricted view datasources if they share the same policy?
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:66-66 · docs copy, copied 2026-11-28 · § What is the difference between MDOs and linking two distinct object types with a foreign key relation? How should users decide between these options?
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:74-74 · docs copy, copied 2026-11-28 · § Is there a limit to the number of datasources an object type can have?
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:78-78 · docs copy, copied 2026-11-28 · § Can I use MDOs with streaming object types?
- also: palantir/docs/foundry/object-permissioning/managing-object-security.md:99-99 · docs copy, copied 2026-11-28 · § Multi-data source object types
- also: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:70-70 · docs copy, copied 2026-11-28 · § Which objects appear if two column-wise datasources for an object have different sets of primary keys?

## `language-data.object-type`: What does an object type model, and how do an object type, an object and an object set differ?

- decides: palantir/docs/foundry/object-link-types/object-types-overview.md:11-13 · docs copy, copied 2026-11-28 · § Object types
- decides: palantir/docs/foundry/object-link-types/object-types-overview.md:19-19 · docs copy, copied 2026-11-28 · § Object types
- decides: palantir/docs/foundry/object-link-types/type-reference.md:11-14 · docs copy, copied 2026-11-28 · § Types reference
- decides: palantir/docs/foundry/object-link-types/type-reference.md:69-75 · docs copy, copied 2026-11-28 · § Object type definitions
- decides: palantir/docs/foundry/ontology/core-concepts.md:41-41 · docs copy · § Object type
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:55-60 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:110-110 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:242-248 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/ontologies/query-compute-usage.md:17-19 · docs copy, copied 2026-11-28 · § Core concepts: Object types and object sets
- also: palantir/docs/foundry/ontology/core-concepts.md:25-33 · docs copy · § Ontology
- also: palantir/docs/foundry/ontology/overview.md:19-19 · docs copy · § Object and link types

## `language-data.process-state`: How should the state of an entity that moves through a process be modelled on its object type, and when must parallel states be split?

- decides: palantir/docs/foundry/machinery/core-concepts.md:15-17 · docs copy, copied 2026-11-28 · § Process
- decides: palantir/docs/foundry/machinery/core-concepts.md:21-21 · docs copy, copied 2026-11-28 · § State
- decides: palantir/docs/foundry/machinery/core-concepts.md:25-25 · docs copy, copied 2026-11-28 · § State
- decides: palantir/docs/foundry/machinery/core-concepts.md:27-29 · docs copy, copied 2026-11-28 · § State
- decides: palantir/docs/foundry/machinery/draw-a-graph.md:61-61 · docs copy, copied 2026-11-28 · § Multiple object types
- also: palantir/docs/foundry/machinery/analyze-and-monitor.md:39-41 · docs copy, copied 2026-11-28 · § Inputs
- also: palantir/docs/foundry/machinery/connect-data.md:21-23 · docs copy, copied 2026-11-28 · § Process objects
- also: palantir/docs/foundry/machinery/connect-data.md:25-29 · docs copy, copied 2026-11-28 · § Process objects
- also: palantir/docs/foundry/machinery/core-concepts.md:33-33 · docs copy, copied 2026-11-28 · § Action and automations
- also: palantir/docs/foundry/machinery/draw-a-graph.md:35-37 · docs copy, copied 2026-11-28 · § Adding states, actions, and automations
- also: palantir/docs/foundry/machinery/overview.md:11-11 · docs copy, copied 2026-11-28 · § Machinery

## `language-data.property`: What is a property of an object type, and when should one property be shared by several object types?

- decides: palantir/docs/foundry/object-link-types/properties-overview.md:11-11 · docs copy, copied 2026-11-28 · § Properties
- decides: palantir/docs/foundry/ontology/core-concepts.md:47-47 · docs copy · § Property
- decides: palantir/docs/foundry/ontology/core-concepts.md:53-53 · docs copy · § Shared property
- also: palantir/docs/foundry/object-link-types/properties-overview.md:17-17 · docs copy, copied 2026-11-28 · § Properties
- also: palantir/docs/foundry/object-link-types/shared-property-overview.md:13-13 · docs copy, copied 2026-11-28 · § Shared properties

## `language-data.property-display`: How are a property's values formatted and rendered in applications, and which rule wins when several apply?

- decides: palantir/docs/foundry/object-link-types/conditional-formatting.md:9-9 · docs copy, copied 2026-11-28
- decides: palantir/docs/foundry/object-link-types/conditional-formatting.md:66-72 · docs copy, copied 2026-11-28 · § Copy rules
- decides: palantir/docs/foundry/object-link-types/conditional-formatting.md:78-78 · docs copy, copied 2026-11-28 · § Will this work with existing type classes?
- decides: palantir/docs/foundry/object-link-types/conditional-formatting.md:82-82 · docs copy, copied 2026-11-28 · § Will this work with editable properties in Object Views?
- decides: palantir/docs/foundry/object-link-types/metadata-typeclasses.md:11-17 · docs copy, copied 2026-11-28 · § Type classes
- decides: palantir/docs/foundry/object-link-types/value-formatting.md:11-11 · docs copy, copied 2026-11-28 · § Add value formatting
- decides: palantir/docs/foundry/object-link-types/value-formatting.md:68-68 · docs copy, copied 2026-11-28 · § Date and time formatting options
- decides: palantir/docs/foundry/object-link-types/value-formatting.md:84-88 · docs copy, copied 2026-11-28 · § Will this work with existing type classes?
- also: palantir/docs/foundry/object-link-types/create-shared-property.md:35-35 · docs copy, copied 2026-11-28 · § Create a shared property
- also: palantir/docs/foundry/object-link-types/value-formatting.md:78-78 · docs copy, copied 2026-11-28 · § User ID formatting

## `language-data.regex-search`: What must a string property enable for regular-expression search, and how does such a pattern match the property's value?

- decides: palantir/docs/foundry/ontology/search-syntax.md:17-17 · docs copy, copied 2026-12-05 · § Regular expression
- decides: palantir/docs/foundry/ontology/search-syntax.md:18-18 · docs copy, copied 2026-12-05 · § Regular expression
- decides: palantir/docs/foundry/ontology/search-syntax.md:19-19 · docs copy, copied 2026-12-05 · § Regular expression
- also: palantir/docs/foundry/ontology/search-syntax.md:39-40 · docs copy, copied 2026-12-05 · § Supported operators
