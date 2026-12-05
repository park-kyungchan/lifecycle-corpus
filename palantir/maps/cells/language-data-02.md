Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: data (`language-data`) (part 2 of 2)

How the Ontology names what exists: object types, their properties, the link types between them and the interfaces that several object types share.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

Part 2 of 2, listed in palantir/maps/cells/language-data.md; previous palantir/maps/cells/language-data-01.md.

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

## `language-data.render-hints`: Which render hints should a property have, and how do they change its indexing, search and sort?

- decides: palantir/docs/foundry/functions/typescript-v2-migration.md:146-150 · docs copy, copied 2026-11-28 · § Query the Ontology
- decides: palantir/docs/foundry/object-link-types/create-shared-property.md:34-34 · docs copy, copied 2026-11-28 · § Create a shared property
- decides: palantir/docs/foundry/object-link-types/metadata-render-hints.md:11-13 · docs copy, copied 2026-11-28 · § Render hints
- decides: palantir/docs/foundry/object-link-types/metadata-render-hints.md:21-28 · docs copy, copied 2026-11-28 · § Render hints
- decides: palantir/docs/foundry/object-link-types/metadata-render-hints.md:38-38 · docs copy, copied 2026-11-28 · § Render hints
- decides: palantir/docs/foundry/object-link-types/metadata-render-hints.md:39-39 · docs copy, copied 2026-11-28 · § Render hints
- also: palantir/docs/foundry/interfaces/edit-interface-definition.md:36-36 · docs copy, copied 2026-11-28 · § Add new properties
- also: palantir/docs/foundry/object-link-types/metadata-render-hints.md:33-33 · docs copy, copied 2026-11-28 · § Render hints
- also: palantir/docs/foundry/object-link-types/metadata-typeclasses.md:50-50 · docs copy, copied 2026-11-28 · § Type classes

## `language-data.required`: Should a property be required, when is a missing value rejected, and can a required property still end up null?

- decides: palantir/docs/foundry/object-link-types/required-properties.md:11-11 · docs copy, copied 2026-11-28 · § Required properties
- decides: palantir/docs/foundry/object-link-types/required-properties.md:15-20 · docs copy, copied 2026-11-28 · § Summary of required properties
- decides: palantir/docs/foundry/object-link-types/required-properties.md:30-30 · docs copy, copied 2026-11-28 · § Create a required property
- decides: palantir/docs/foundry/object-link-types/required-properties.md:36-38 · docs copy, copied 2026-11-28 · § Required properties that allow empty arrays
- decides: palantir/docs/foundry/object-link-types/required-properties.md:44-44 · docs copy, copied 2026-11-28 · § Required properties for object types with multiple backing datasources
- also: palantir/docs/foundry/object-link-types/required-properties.md:97-97 · docs copy, copied 2026-11-28 · § Required properties for object types with multiple backing datasources

## `language-data.semantic-search`: How should objects be prepared for semantic search: which embedding model, which chunk size, and which fields stored on each chunk?

- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:15-15 · docs copy, copied 2026-11-28 · § Multimodal models
- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:22-22 · docs copy, copied 2026-11-28 · § Multimodal models
- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:26-26 · docs copy, copied 2026-11-28 · § Embedding models
- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:30-30 · docs copy, copied 2026-11-28 · § Embedding models
- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:31-31 · docs copy, copied 2026-11-28 · § Embedding models
- decides: palantir/docs/foundry/ontology/aip-multimodal-and-embedding-models.md:33-33 · docs copy, copied 2026-11-28 · § Embedding models
- decides: palantir/docs/foundry/ontology/document-processing.md:17-17 · docs copy, copied 2026-11-28 · § Data extraction
- decides: palantir/docs/foundry/ontology/document-processing.md:33-33 · docs copy, copied 2026-11-28 · § Chunking
- decides: palantir/docs/foundry/ontology/document-processing.md:35-35 · docs copy, copied 2026-11-28 · § Chunking
- decides: palantir/docs/foundry/ontology/document-processing.md:48-48 · docs copy, copied 2026-11-28 · § Chunking example
- decides: palantir/docs/foundry/ontology/document-processing.md:112-112 · docs copy, copied 2026-11-28 · § Chunking example
- decides: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:11-13 · docs copy, copied 2026-12-05 · § Using custom models to create a semantic search workflow
- decides: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:112-112 · docs copy, copied 2026-12-05 · § 1. Create embeddings using models in Foundry
- decides: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:118-121 · docs copy, copied 2026-12-05 · § 2. Create object type
- decides: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:19-19 · docs copy, copied 2026-12-05 · § Instructions
- also: palantir/docs/foundry/ontology/document-processing.md:19-19 · docs copy, copied 2026-11-28 · § Data extraction
- also: palantir/docs/foundry/ontology/document-processing.md:41-41 · docs copy, copied 2026-11-28 · § Chunking
- also: palantir/docs/foundry/ontology/overview-semantic-search.md:11-11 · docs copy, copied 2026-11-28 · § Semantic search
- also: palantir/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md:37-37 · docs copy, copied 2026-12-05 · § Generate embeddings and create object type

## `language-data.shared-property`: What does a shared property define once for every object type that uses it, and what must a type's column match to use it?

- decides: palantir/docs/foundry/object-link-types/create-shared-property.md:27-31 · docs copy, copied 2026-11-28 · § Create a shared property
- decides: palantir/docs/foundry/object-link-types/edit-shared-property.md:44-46 · docs copy, copied 2026-11-28 · § Delete a shared property
- decides: palantir/docs/foundry/object-link-types/shared-property-overview.md:11-15 · docs copy, copied 2026-11-28 · § Shared properties
- decides: palantir/docs/foundry/object-link-types/struct-shared-properties.md:11-11 · docs copy, copied 2026-11-28 · § Struct properties and shared property types
- decides: palantir/docs/foundry/object-link-types/struct-shared-properties.md:43-43 · docs copy, copied 2026-11-28 · § Attach a struct type shared property
- decides: palantir/docs/foundry/object-link-types/use-shared-property.md:22-22 · docs copy, copied 2026-11-28 · § Use shared properties on object types
- decides: palantir/docs/foundry/object-link-types/use-shared-property.md:23-23 · docs copy, copied 2026-11-28 · § Use shared properties on object types
- decides: palantir/docs/foundry/object-link-types/use-shared-property.md:24-24 · docs copy, copied 2026-11-28 · § Use shared properties on object types
- also: palantir/docs/foundry/object-link-types/shared-property-metadata.md:11-21 · docs copy, copied 2026-11-28 · § Metadata reference

## `language-data.status`: What does the status of an object type, link type or property permit: may an active one be deleted, renamed or re-keyed?

- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:65-70 · docs copy, copied 2026-11-28 · § Delete a link type
- decides: palantir/docs/foundry/object-link-types/edit-link-types.md:96-99 · docs copy, copied 2026-11-28 · § Edit a link type’s metadata
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:78-81 · docs copy, copied 2026-11-28 · § Delete an object type
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:120-123 · docs copy, copied 2026-11-28 · § Edit an object type’s metadata
- decides: palantir/docs/foundry/object-link-types/edit-properties.md:13-17 · docs copy, copied 2026-11-28 · § Delete a property
- decides: palantir/docs/foundry/object-link-types/edit-properties.md:36-42 · docs copy, copied 2026-11-28 · § Edit a property type’s metadata
- decides: palantir/docs/foundry/object-link-types/link-type-metadata.md:15-15 · docs copy, copied 2026-11-28 · § Metadata reference
- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:19-27 · docs copy, copied 2026-11-28 · § Available Status Values
- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:29-41 · docs copy, copied 2026-11-28 · § `Promoted` status (object types only)
- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:45-50 · docs copy, copied 2026-11-28 · § Operations that are not allowed
- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:69-82 · docs copy, copied 2026-11-28 · § Edit a status
- decides: palantir/docs/foundry/object-link-types/metadata-statuses.md:84-90 · docs copy, copied 2026-11-28 · § Edit a status
- also: palantir/docs/foundry/interfaces/interface-metadata.md:18-18 · docs copy, copied 2026-11-28 · § Metadata reference
- also: palantir/docs/foundry/object-link-types/metadata-statuses.md:59-63 · docs copy, copied 2026-11-28 · § Edit a status

## `language-data.struct`: When should related fields be one struct property rather than several flat properties?

- decides: palantir/docs/foundry/object-link-types/structs-overview.md:11-11 · docs copy, copied 2026-11-28 · § Structs
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:81-91 · docs copy, copied 2026-11-20 · § Best practices
- also: palantir/docs/foundry/ontology/ontology-structural-guidance.md:118-135 · docs copy, copied 2026-11-20 · § Key benefits
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:101-103 · talk transcript, devcon5 · § [12:32-17:50] Structs, reducers and struct main fields · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:105-107 · talk transcript, devcon5 · § [12:32-17:50] Structs, reducers and struct main fields · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:109-109 · talk transcript, devcon5 · § [12:32-17:50] Structs, reducers and struct main fields · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:115-115 · talk transcript, devcon5 · § [12:32-17:50] Structs, reducers and struct main fields · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:117-117 · talk transcript, devcon5 · § [12:32-17:50] Structs, reducers and struct main fields · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md

## `language-data.struct-main-fields`: Should a struct mark its core fields apart from its metadata fields, and what does that change for display, queries and interfaces?

- decides: palantir/docs/foundry/object-link-types/struct-main-fields.md:15-17 · docs copy, copied 2026-12-05 · § Struct main fields \[Beta]
- decides: palantir/docs/foundry/object-link-types/struct-main-fields.md:21-27 · docs copy, copied 2026-12-05 · § When to use struct main fields
- decides: palantir/docs/foundry/object-link-types/struct-main-fields.md:76-78 · docs copy, copied 2026-12-05 · § Limitations and considerations
- decides: palantir/docs/foundry/object-link-types/struct-main-fields.md:82-84 · docs copy, copied 2026-12-05 · § Can I change which fields are main fields later?
- decides: palantir/docs/foundry/object-link-types/struct-main-fields.md:86-88 · docs copy, copied 2026-12-05 · § Do main fields affect how Foundry stores data?

## `language-data.struct-support`: Where can a struct property be used today: as an action parameter, in functions, search, the SDK and as a key?

- decides: palantir/docs/foundry/action-types/actions-on-structs.md:11-11 · docs copy, copied 2026-11-28 · § Actions on structs
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:80-119 · docs copy, copied 2026-11-28 · § Edit struct properties
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:214-216 · docs copy, copied 2026-11-28 · § Edits on struct properties
- decides: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:293-295 · docs copy, copied 2026-11-28 · § Create an object type that implements the `MILSTD 2525C Symbol` interface
- decides: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:536-538 · docs copy, copied 2026-11-28 · § The **Bulk create objects** table reports that the tabular view is unavailable
- decides: palantir/docs/foundry/object-link-types/properties-overview.md:31-31 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/object-link-types/structs-overview.md:13-13 · docs copy, copied 2026-11-28 · § Structs
- decides: palantir/docs/foundry/object-link-types/structs-overview.md:17-34 · docs copy, copied 2026-11-28 · § Struct configuration
- decides: palantir/docs/foundry/object-link-types/structs-overview.md:36-40 · docs copy, copied 2026-11-28 · § Query semantics
- decides: palantir/docs/foundry/object-link-types/structs-overview.md:42-53 · docs copy, copied 2026-11-28 · § Current levels of support
- decides: palantir/docs/foundry/object-link-types/structs-overview.md:55-55 · docs copy, copied 2026-11-28 · § Current levels of support
- also: palantir/docs/foundry/functions/types-reference.md:739-741 · docs copy, copied 2026-11-28 · § Struct/custom type
- also: palantir/docs/foundry/functions/types-reference.md:1044-1044 · docs copy, copied 2026-11-28 · § Object

## `language-data.type-groups`: How should object types be organized and labelled so that people and tools find them?

- decides: palantir/docs/foundry/object-link-types/type-groups.md:11-11 · docs copy, copied 2026-11-28 · § Object type groups
- decides: palantir/docs/foundry/object-link-types/type-groups.md:29-31 · docs copy, copied 2026-11-28 · § Group permissions
- decides: palantir/docs/foundry/object-link-types/type-groups.md:41-41 · docs copy, copied 2026-11-28 · § Group name visibility
- also: palantir/docs/foundry/object-link-types/create-object-type.md:165-181 · docs copy, copied 2026-11-28 · § Add a group to an object type
- also: palantir/docs/foundry/object-link-types/type-groups.md:47-47 · docs copy, copied 2026-11-28 · § Migration of partially visible groups

## `language-data.value-type`: What is a value type, what may it constrain, and where is it defined and shared?

- decides: palantir/docs/foundry/object-link-types/type-reference.md:77-81 · docs copy, copied 2026-11-28 · § Value types
- decides: palantir/docs/foundry/object-link-types/type-reference.md:81-81 · docs copy, copied 2026-11-28 · § Value types
- decides: palantir/docs/foundry/object-link-types/use-value-type.md:11-16 · docs copy, copied 2026-11-28 · § Use value types
- decides: palantir/docs/foundry/object-link-types/use-value-type.md:24-26 · docs copy, copied 2026-11-28 · § Assign a value type to a property
- decides: palantir/docs/foundry/object-link-types/use-value-type.md:38-38 · docs copy, copied 2026-11-28 · § Constrain an action parameter with a value type
- decides: palantir/docs/foundry/object-link-types/use-value-type.md:40-40 · docs copy, copied 2026-11-28 · § Constrain an action parameter with a value type
- decides: palantir/docs/foundry/object-link-types/value-type-constraints.md:11-19 · docs copy, copied 2026-11-28 · § Value type constraints
- decides: palantir/docs/foundry/object-link-types/value-type-constraints.md:21-31 · docs copy, copied 2026-11-28 · § Value type constraints
- decides: palantir/docs/foundry/object-link-types/value-types-overview.md:11-11 · docs copy, copied 2026-11-28 · § Value types
- decides: palantir/docs/foundry/object-link-types/value-types-overview.md:13-13 · docs copy, copied 2026-11-28 · § Value types
- decides: palantir/docs/foundry/object-link-types/value-types-permissions.md:11-13 · docs copy, copied 2026-11-28 · § Value type permissions
- decides: palantir/docs/foundry/object-link-types/value-types-versions.md:11-11 · docs copy, copied 2026-11-28 · § Value type versions
- decides: palantir/docs/foundry/object-link-types/value-types-versions.md:13-13 · docs copy, copied 2026-11-28 · § Value type versions
- decides: palantir/docs/foundry/object-link-types/value-types-versions.md:17-17 · docs copy, copied 2026-11-28 · § Value type versions
- also: palantir/docs/foundry/action-types/parameter-overview.md:13-13 · docs copy, copied 2026-11-28 · § Parameters
- also: palantir/docs/foundry/object-link-types/create-value-type.md:11-16 · docs copy, copied 2026-11-28 · § Create a value type
- also: palantir/docs/foundry/object-link-types/create-value-type.md:20-23 · docs copy, copied 2026-11-28 · § Create a value type
- also: palantir/docs/foundry/object-link-types/value-types-overview.md:15-17 · docs copy, copied 2026-11-28 · § Value types

## Conflict `language-data.interface-implementing-object-type-limits`: How many object types may implement a searchable and a non-searchable interface.

- searchable: 90; non-searchable: 5,000 · palantir/docs/foundry/interfaces/interface-metadata.md:19-19 · undated · docs copy, copied 2026-11-28
- searchable: 75 (raised from 50); non-searchable: 1,000 · palantir/docs/foundry/release-notes/2026.md:4470-4474 · 2026-09-17 · docs copy, copied 2026-12-05
- current: searchable 90, non-searchable 5,000. Why: The metadata page copy (copied 2026-11-28) is later than the 2026-09-17 release note and both limits only ever rose; no release note announces the rise to 90/5,000, so this is an inference.
