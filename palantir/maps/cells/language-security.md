Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: security (`language-security`)

How the Ontology states who may see and change what: permissions, markings and the security policies of objects and properties.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `language-security.action-authorization`: How are the markings an action may read and the minimum security of what it writes bounded, and may an action declassify data?

- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:15-15 · docs copy, copied 2026-11-28 · § Read and write authorizations
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:19-21 · docs copy, copied 2026-11-28 · § Read authorization
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:25-25 · docs copy, copied 2026-11-28 · § Write authorization
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:27-27 · docs copy, copied 2026-11-28 · § Write authorization
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:29-29 · docs copy, copied 2026-11-28 · § Write authorization
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:33-33 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:35-35 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:37-37 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:39-41 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:45-53 · docs copy, copied 2026-11-28 · § Authorization rules by marking category
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:79-79 · docs copy, copied 2026-11-28 · § Configure read and write authorizations

## `language-security.action-permission`: Who may run an action, and what else must the user be granted to run it?

- decides: palantir/docs/foundry/action-types/action-log.md:58-58 · docs copy, copied 2026-12-05 · § Action log Ontology
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:22-24 · docs copy, copied 2026-11-28 · § Actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:102-104 · docs copy, copied 2026-11-28 · § Permissions
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:117-117 · docs copy, copied 2026-11-28 · § Limitations of interface action rules
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:81-81 · docs copy, copied 2026-11-28 · § Security
- decides: palantir/docs/foundry/action-types/permissions.md:19-19 · docs copy, copied 2026-11-28 · § Apply action
- decides: palantir/docs/foundry/action-types/permissions.md:23-25 · docs copy, copied 2026-11-28 · § Apply action
- decides: palantir/docs/foundry/action-types/permissions.md:37-37 · docs copy, copied 2026-11-28 · § Action log permissions
- decides: palantir/docs/foundry/action-types/permissions.md:41-41 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/action-types/permissions.md:43-43 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/action-types/permissions.md:45-47 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/action-types/permissions.md:49-49 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/action-types/permissions.md:51-51 · docs copy, copied 2026-11-28 · § Object edits permissions
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:27-31 · docs copy, copied 2026-11-28 · § Permissions
- decides: palantir/docs/foundry/functions/permissions.md:69-69 · docs copy, copied 2026-12-05 · § Function permissions
- decides: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:55-57 · docs copy, copied 2026-11-28 · § Security configuration
- decides: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:77-77 · docs copy, copied 2026-11-28 · § Bulk migration of Ontology resources
- decides: palantir/docs/foundry/platform-overview/overview.md:105-105 · docs copy · § Actions
- also: palantir/docs/foundry/action-types/permissions.md:29-29 · docs copy, copied 2026-11-28 · § Submission criteria
- also: palantir/docs/foundry/functions/webhooks.md:257-257 · docs copy, copied 2026-11-28 · § Permissions
- also: palantir/docs/foundry/object-edits/permission-checks.md:11-11 · docs copy, copied 2026-11-28 · § Permission checks when applying an Action
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:134-134 · docs copy, copied 2026-11-28 · § Permissions for editing action types
- also: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:88-93 · docs copy, copied 2026-11-28 · § Bulk migration of Ontology resources

## `language-security.datasource-permissions`: Do an object type's objects take their permissions from its backing datasource, and what grants them when it has none?

- decides: palantir/docs/foundry/object-link-types/create-object-type.md:50-50 · docs copy, copied 2026-11-28 · § Choosing a backing datasource
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:58-61 · docs copy, copied 2026-11-28 · § Create an object type without a backing datasource
- decides: palantir/docs/foundry/object-link-types/create-object-type.md:121-125 · docs copy, copied 2026-11-28 · § Configure security policies
- decides: palantir/docs/foundry/object-link-types/edit-object-type.md:94-96 · docs copy, copied 2026-11-28 · § Add or remove a backing datasource
- decides: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:19-22 · docs copy, copied 2026-11-28 · § Use restricted views to back object types
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:38-38 · docs copy, copied 2026-11-28 · § Data source policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:40-42 · docs copy, copied 2026-11-28 · § Data source policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:69-70 · docs copy, copied 2026-11-28 · § Object input data sources
- decides: palantir/docs/foundry/object-permissioning/multi-datasource-objects.md:52-52 · docs copy, copied 2026-11-28 · § What happens if a user cannot view some of the input datasources for a given object type? What will the user experience be like?
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:23-23 · docs copy, copied 2026-11-28 · § Ontology permissions
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:41-44 · docs copy, copied 2026-11-28 · § Viewing object types and objects
- also: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:11-11 · docs copy, copied 2026-11-28 · § Migrate to project-based permissions

## `language-security.design`: How should an Ontology's security be designed, and should object types be split to enforce it?

- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:301-313 · docs copy, copied 2026-11-20 · § Best practices
- decides: palantir/docs/foundry/ontology/ontology-structural-guidance.md:343-358 · docs copy, copied 2026-11-20 · § Impact of incorrect security design
- said (latest): palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:139-139 · talk transcript, devcon5 · § [19:33-22:55] Layered security and entity resolution · confirmed by palantir/docs/foundry/ontology/ontology-structural-guidance.md

## `language-security.dropdown-filter`: May an action's object dropdown filter on a static value without exposing data to users who cannot see those objects?

- decides: palantir/docs/foundry/action-types/dropdown-security.md:11-11 · docs copy, copied 2026-11-28 · § Object dropdown security considerations
- decides: palantir/docs/foundry/action-types/dropdown-security.md:21-26 · docs copy, copied 2026-11-28 · § Example: Data privacy issue
- decides: palantir/docs/foundry/action-types/dropdown-security.md:32-32 · docs copy, copied 2026-11-28 · § Technical details
- decides: palantir/docs/foundry/action-types/dropdown-security.md:34-36 · docs copy, copied 2026-11-28 · § Technical details
- decides: palantir/docs/foundry/action-types/parameters-filter.md:39-39 · docs copy, copied 2026-11-28 · § Data privacy implications

## `language-security.edit-changes-access`: Can an edit to a property that a security policy references change who may see the object?

- decides: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:39-41 · docs copy, copied 2026-11-28 · § Ontology edits
- also: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:49-49 · docs copy, copied 2026-11-28 · § Ontology edits

## `language-security.edit-permission-datasources`: What must a user be able to view to create, edit, delete or link an object whose properties come from several datasources?

- decides: palantir/docs/foundry/object-edits/permission-checks.md:15-18 · docs copy, copied 2026-11-28 · § Edits of single-datasource objects
- decides: palantir/docs/foundry/object-edits/permission-checks.md:20-20 · docs copy, copied 2026-11-28 · § Edits of single-datasource objects
- decides: palantir/docs/foundry/object-edits/permission-checks.md:36-38 · docs copy, copied 2026-11-28 · § Create object
- decides: palantir/docs/foundry/object-edits/permission-checks.md:40-40 · docs copy, copied 2026-11-28 · § Create object
- decides: palantir/docs/foundry/object-edits/permission-checks.md:44-48 · docs copy, copied 2026-11-28 · § Edit or modify object
- decides: palantir/docs/foundry/object-edits/permission-checks.md:52-54 · docs copy, copied 2026-11-28 · § Delete object
- decides: palantir/docs/foundry/object-edits/permission-checks.md:58-60 · docs copy, copied 2026-11-28 · § Create link
- decides: palantir/docs/foundry/object-edits/permission-checks.md:64-66 · docs copy, copied 2026-11-28 · § Delete link
- also: palantir/docs/foundry/object-edits/permission-checks.md:24-30 · docs copy, copied 2026-11-28 · § Edits of multi-datasource objects

## `language-security.function-permission`: Who may execute a published function, and what must they be granted beyond the function itself?

- decides: palantir/docs/foundry/functions/permissions.md:61-67 · docs copy, copied 2026-12-05 · § Function permissions
- decides: palantir/docs/foundry/functions/permissions.md:69-69 · docs copy, copied 2026-12-05 · § Function permissions
- decides: palantir/docs/foundry/functions/webhooks.md:247-257 · docs copy, copied 2026-11-28 · § Permissions

## `language-security.mandatory-control`: How should a per-object marking, organization or classification be held on an object type, and what enforces it?

- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:33-33 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:11-13 · docs copy, copied 2026-12-05 · § Mandatory control properties
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:17-22 · docs copy, copied 2026-12-05 · § How to use mandatory control properties
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:60-72 · docs copy, copied 2026-12-05 · § Markings
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:74-82 · docs copy, copied 2026-12-05 · § Classifications
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:86-94 · docs copy, copied 2026-12-05 · § Datasource-level permissioning
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:96-105 · docs copy, copied 2026-12-05 · § Validations
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:107-108 · docs copy, copied 2026-12-05 · § Validations
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:116-122 · docs copy, copied 2026-12-05 · § Mandatory controls in actions
- also: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:33-35 · docs copy, copied 2026-12-05 · § Use mandatory control properties with object security policies
- also: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:112-112 · docs copy, copied 2026-12-05 · § Validations

## `language-security.not-membership`: May a submission criterion or a granular policy test that a user is not in a group, marking or organization?

- decides: palantir/docs/foundry/action-types/submission-criteria.md:44-44 · docs copy, copied 2026-11-20 · § Current user
- decides: palantir/docs/foundry/object-indexing/data-restrictions.md:37-37 · docs copy, copied 2026-12-05 · § Property type restrictions
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:51-53 · docs copy, copied 2026-12-05 · § Configure object and property security policies

## `language-security.object-policies`: How do object and property security policies decide whether a user sees an object and each property?

- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:20-22 · docs copy, copied 2026-11-28 · § Manage object security
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:26-26 · docs copy, copied 2026-11-28 · § Object and property security policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:28-28 · docs copy, copied 2026-11-28 · § Object and property security policies
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:11-15 · docs copy, copied 2026-12-05 · § Object and property security policies
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:23-35 · docs copy, copied 2026-12-05 · § Configure object and property security policies
- decides: palantir/docs/foundry/ontology/persisted-scenario.md:96-96 · docs copy, copied 2026-11-28 · § Control access to and govern persisted scenarios
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:672-691 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/object-permissioning/managing-object-security.md:11-11 · docs copy, copied 2026-11-28 · § Manage object security
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:37-49 · docs copy, copied 2026-12-05 · § Configure object and property security policies
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:61-61 · docs copy, copied 2026-12-05 · § Configure object and property security policies
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:71-76 · docs copy, copied 2026-12-05 · § Permissions to download object data
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:136-140 · docs copy, copied 2026-12-05 · § Compare user markings to constant markings
- also: palantir/writing/blog/connecting-agents-to-decisions-277dee8ddb40.md:72-72 · publisher writing: blog, copied 2026-11-20 · § Connecting Agents to Decisions
- said (latest): palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:117-117 · talk transcript, devcon5 · § [08:48-10:56] Object Security Policies · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- said: palantir/talks/devcon5/devcon5-05-dz20P3j3GMc.md:119-123 · talk transcript, devcon5 · § [08:48-10:56] Object Security Policies · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:129-129 · talk transcript, devcon5 · § [19:33-22:55] Layered security and entity resolution · confirmed by palantir/docs/foundry/object-permissioning/object-security-policies.md
- said: palantir/talks/devcon5/devcon5-09-_b2qsKz_Ifk.md:133-133 · talk transcript, devcon5 · § [19:33-22:55] Layered security and entity resolution · not documented yet

## `language-security.policies-or-views`: Should row-level access be an object security policy or a restricted view?

- decides: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:96-98 · docs copy, copied 2026-11-28 · § Create an object type-backing dataset or restricted view
- decides: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:24-24 · docs copy, copied 2026-11-28 · § Use restricted views to back object types
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:46-46 · docs copy, copied 2026-11-28 · § Object and property policies vs. data source policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:54-54 · docs copy, copied 2026-11-28 · § Benefits of object and property security policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:62-62 · docs copy, copied 2026-11-28 · § When to use data source policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:63-63 · docs copy, copied 2026-11-28 · § When to use data source policies
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:78-78 · docs copy, copied 2026-11-28 · § Restricted views
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:174-180 · docs copy, copied 2026-12-05 · § Current object security policy testing limitations
- also: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:17-17 · docs copy, copied 2026-11-28 · § Use restricted views to back object types
- also: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:69-71 · docs copy, copied 2026-11-28 · § Security configuration
- also: palantir/docs/foundry/object-permissioning/managing-object-security.md:55-56 · docs copy, copied 2026-11-28 · § Benefits of object and property security policies
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:178-190 · docs copy, copied 2026-12-05 · § Migrate from restricted views to object security policies

## `language-security.policy-limits`: Who may author a security policy, and what limits a property or granular policy?

- decides: palantir/docs/foundry/object-permissioning/configuring-rv-access-controls.md:30-35 · docs copy, copied 2026-11-28 · § Policy restrictions for indexing
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:67-69 · docs copy, copied 2026-12-05 · § Permissions to edit security policies
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:78-84 · docs copy, copied 2026-12-05 · § Property security policy restrictions
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:94-98 · docs copy, copied 2026-12-05 · § Configure a granular policy
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:118-120 · docs copy, copied 2026-11-28 · § Permissions for editing object types and their properties
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:100-110 · docs copy, copied 2026-12-05 · § Granular policy limits for property security policies
- also: palantir/docs/foundry/object-permissioning/object-security-policies.md:152-165 · docs copy, copied 2026-12-05 · § Materializations with object security policies

## `language-security.project-placement`: In which projects should Ontology resources be saved, and what does moving them to project permissions change and fix for good?

- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:15-17 · docs copy, copied 2026-11-28 · § Migrate to project-based permissions
- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:25-28 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:34-34 · docs copy, copied 2026-11-28 · § Approaches to migration
- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:38-38 · docs copy, copied 2026-11-28 · § Approaches to migration
- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:40-42 · docs copy, copied 2026-11-28 · § Approaches to migration
- decides: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:54-54 · docs copy, copied 2026-11-28 · § How migration changes Marketplace installs
- also: palantir/docs/foundry/ontology-manager/migrate-to-project-based-permissions.md:25-25 · docs copy, copied 2026-11-28 · § Limitations

## `language-security.roles`: What is the Ontology's permission model, and on which resources are roles granted?

- decides: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:11-13 · docs copy, copied 2026-11-28 · § Ontology permissions \[Legacy]
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:39-39 · docs copy, copied 2026-11-28 · § Ontology roles
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:11-11 · docs copy, copied 2026-11-28 · § Ontology permissions
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:39-39 · docs copy, copied 2026-11-28 · § Viewing object types and objects
- decides: palantir/docs/foundry/object-permissioning/overview.md:13-13 · docs copy, copied 2026-11-28 · § Object permissioning
- decides: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:77-77 · docs copy, copied 2026-11-28 · § Bulk migration of Ontology resources
- decides: palantir/docs/foundry/ontology/core-concepts.md:71-71 · docs copy · § Roles
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:19-22 · docs copy, copied 2026-11-28 · § Ontology permissions \[Legacy]
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:24-24 · docs copy, copied 2026-11-28 · § Ontology permissions \[Legacy]
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:37-37 · docs copy, copied 2026-11-28 · § Ontology roles
- also: palantir/docs/foundry/object-permissioning/ontology-permissions.md:13-13 · docs copy, copied 2026-11-28 · § Ontology permissions
- also: palantir/docs/foundry/object-permissioning/ontology-permissions.md:35-35 · docs copy, copied 2026-11-28 · § Example of project-based permission
- also: palantir/docs/foundry/object-permissioning/overview.md:17-17 · docs copy, copied 2026-11-28 · § Ontology resources
- also: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:11-13 · docs copy, copied 2026-11-28 · § Ontology roles migration \[Legacy]
- also: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:23-25 · docs copy, copied 2026-11-28 · § Ontology roles migration \[Legacy]
- also: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:80-82 · docs copy, copied 2026-11-28 · § Bulk migration of Ontology resources
- also: palantir/docs/foundry/ontology-manager/ontology-roles-migration.md:141-141 · docs copy, copied 2026-11-28 · § Will there be any changes in object-aware applications?

## `language-security.schema-edit-permission`: Who may create or change an object type, link type, shared property or action type, and what must they hold on the resources it touches?

- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:52-55 · docs copy, copied 2026-11-28 · § Edit permissions for links and actions
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:54-54 · docs copy, copied 2026-11-28 · § Edit permissions for links and actions
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:67-74 · docs copy, copied 2026-11-28 · § Classification-based access controls (CBAC)
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:45-49 · docs copy, copied 2026-11-28 · § Create new resources with Ontology roles
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:55-55 · docs copy, copied 2026-11-28 · § Permissions for editing object types and their properties
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:63-68 · docs copy, copied 2026-11-28 · § Permissions for editing link types
- also: palantir/docs/foundry/object-permissioning/ontology-permissions-legacy.md:72-82 · docs copy, copied 2026-11-28 · § Permissions for editing action types

## `language-security.shared-ontology`: What does one Ontology hold, which organizations may reach it, and when should it be shared rather than private?

- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:11-18 · docs copy, copied 2026-11-28 · § Ontologies
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:24-24 · docs copy, copied 2026-11-28 · § Relation with spaces
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:28-28 · docs copy, copied 2026-11-28 · § Private vs. shared ontologies
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:39-39 · docs copy, copied 2026-11-28 · § When to use a private ontology
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:43-43 · docs copy, copied 2026-11-28 · § When to use a private ontology
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:47-47 · docs copy, copied 2026-11-28 · § When to use a shared ontology
- decides: palantir/docs/foundry/ontologies/ontologies-overview.md:53-55 · docs copy, copied 2026-11-28 · § When to use a shared ontology
- decides: palantir/docs/foundry/ontologies/shared-ontologies.md:11-11 · docs copy, copied 2026-11-28 · § Shared ontologies
- also: palantir/docs/foundry/ontologies/shared-ontologies.md:13-13 · docs copy, copied 2026-11-28 · § Shared ontologies
