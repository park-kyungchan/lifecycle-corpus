Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Language: action (`language-action`)

How the Ontology states what may change: action types with their rules and submission criteria, and automations that start them from conditions on objects or time.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `language-action.action-scope`: How broad should an action type be: one business operation, or one edit of one property?

- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:363-363 · docs copy, copied 2026-11-20 · § Solution
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:372-377 · docs copy, copied 2026-11-20 · § Indicators
- decides: palantir/docs/foundry/ontology/ontology-anti-patterns.md:391-431 · docs copy, copied 2026-11-20 · § Problems
- also: palantir/docs/foundry/action-types/parameters-override.md:11-11 · docs copy, copied 2026-11-28 · § Overrides

## `language-action.action-surfaces`: Where does an action appear to users, and how does a single action type differ from a bulk one?

- decides: palantir/docs/foundry/action-types/use-actions.md:13-13 · docs copy, copied 2026-12-05 · § Use actions in the platform
- decides: palantir/docs/foundry/action-types/use-actions.md:15-15 · docs copy, copied 2026-12-05 · § Use actions in the platform
- also: palantir/docs/foundry/action-types/use-actions.md:23-30 · docs copy, copied 2026-12-05 · § Object views
- also: palantir/docs/foundry/action-types/use-actions.md:32-32 · docs copy, copied 2026-12-05 · § Object views
- also: palantir/docs/foundry/action-types/use-actions.md:36-54 · docs copy, copied 2026-12-05 · § Object Explorer
- also: palantir/docs/foundry/action-types/use-actions.md:62-70 · docs copy, copied 2026-12-05 · § Workshop

## `language-action.action-type`: What is an action type, and what does one submission of an action change?

- decides: palantir/docs/foundry/action-types/overview.md:15-17 · docs copy, copied 2026-11-20 · § Action types
- decides: palantir/docs/foundry/object-edits/overview.md:13-13 · docs copy, copied 2026-11-28 · § Object edits and materializations
- decides: palantir/docs/foundry/ontology/core-concepts.md:65-65 · docs copy · § Action type
- decides: palantir/docs/foundry/ontology/why-ontology.md:57-61 · docs copy, copied 2026-11-20 · § Action
- also: palantir/docs/foundry/action-types/overview.md:19-28 · docs copy, copied 2026-11-20 · § Action types
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:122-124 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:269-276 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/object-edits/overview.md:11-11 · docs copy, copied 2026-11-28 · § Object edits and materializations
- also: palantir/docs/foundry/ontology/overview.md:25-25 · docs copy · § Action types and functions
- also: palantir/docs/foundry/platform-overview/overview.md:103-103 · docs copy · § Actions

## `language-action.attachment`: How does an action upload an attachment, which permissions govern it, and which limits bind it?

- decides: palantir/docs/foundry/action-types/upload-attachments.md:11-11 · docs copy, copied 2026-11-28 · § Upload attachments
- decides: palantir/docs/foundry/action-types/upload-attachments.md:17-19 · docs copy, copied 2026-11-28 · § Configuring action types
- decides: palantir/docs/foundry/action-types/upload-attachments.md:23-25 · docs copy, copied 2026-11-28 · § Configuring object types
- decides: palantir/docs/foundry/action-types/upload-attachments.md:29-29 · docs copy, copied 2026-11-28 · § Architecture and limits
- decides: palantir/docs/foundry/action-types/upload-attachments.md:31-31 · docs copy, copied 2026-11-28 · § Architecture and limits
- decides: palantir/docs/foundry/action-types/upload-attachments.md:33-33 · docs copy, copied 2026-11-28 · § Architecture and limits
- decides: palantir/docs/foundry/functions/attachments.md:11-13 · docs copy, copied 2026-11-28 · § Attachments
- decides: palantir/docs/foundry/functions/attachments.md:15-15 · docs copy, copied 2026-11-28 · § Attachments
- decides: palantir/docs/foundry/functions/attachments.md:142-142 · docs copy, copied 2026-11-28 · § Create attachments
- decides: palantir/docs/foundry/functions/attachments.md:146-146 · docs copy, copied 2026-11-28 · § Create attachments
- decides: palantir/docs/foundry/ontology-sdk/python-osdk.md:1282-1284 · docs copy, copied 2026-11-28 · § Attachments
- also: palantir/docs/foundry/ontology-sdk/python-osdk-migration.md:460-460 · docs copy, copied 2026-11-28 · § Upload attachment with Python OSDK 2.x

## `language-action.automation`: What can start an automation, a condition on objects or on time, and which effects may it run?

- decides: palantir/docs/foundry/automate/effects.md:15-15 · docs copy, copied 2026-11-20 · § Effects
- decides: palantir/docs/foundry/automate/overview.md:17-17 · docs copy, copied 2026-11-20 · § Automate
- decides: palantir/docs/foundry/automate/overview.md:19-19 · docs copy, copied 2026-11-20 · § Automate
- also: palantir/docs/foundry/automate/condition-objects.md:11-11 · docs copy, copied 2026-12-05 · § Object set conditions
- also: palantir/docs/foundry/automate/effects.md:20-25 · docs copy, copied 2026-11-20 · § Effects
- also: palantir/docs/foundry/automate/effects.md:30-32 · docs copy, copied 2026-11-20 · § Effects
- also: palantir/docs/foundry/automate/effects.md:37-40 · docs copy, copied 2026-11-20 · § Effects
- also: palantir/docs/foundry/automate/effects.md:45-49 · docs copy, copied 2026-11-20 · § Effects
- also: palantir/docs/foundry/automate/overview.md:15-19 · docs copy, copied 2026-11-20 · § Automate
- also: palantir/docs/foundry/automate/overview.md:21-28 · docs copy, copied 2026-11-20 · § Automate
- also: palantir/docs/foundry/automate/overview.md:39-42 · docs copy, copied 2026-11-20 · § Automate
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:538-556 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs
- also: palantir/docs/foundry/machinery/draw-a-graph.md:39-39 · docs copy, copied 2026-11-28 · § Adding states, actions, and automations
- said (latest): palantir/talks/devcon7/devcon7-02-ZZEv9ZwtVXw.md:121-123 · talk transcript, devcon7 · § [19:00-22:37] Agent Manager and an Agent SDK agent · confirmed by palantir/docs/foundry/aip/agent-stack.md
- said: palantir/talks/devcon5/devcon5-04-JDtWhYXHj5k.md:81-81 · talk transcript, devcon5 · § [04:52-07:07] Demo: the billing dashboard and case review · confirmed by palantir/docs/foundry/automate/effects.md

## `language-action.automation-llm-edit`: How does an automation run an LLM function that edits objects?

- decides: palantir/docs/foundry/logic/aip-logic-integration-automate.md:17-20 · docs copy, copied 2026-11-20 · § AIP Logic integration with Automate
- decides: palantir/docs/foundry/logic/staged-writes.md:53-55 · docs copy, copied 2026-11-20 · § Function output is no longer a list of Ontology edits
- also: palantir/docs/foundry/logic/aip-logic-integration-automate.md:39-39 · docs copy, copied 2026-11-20 · § AIP Logic integration with Automate
- also: palantir/docs/foundry/logic/overview.md:19-23 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/logic/staged-writes.md:98-100 · docs copy, copied 2026-11-20 · § Create an automation

## `language-action.form`: How is an action's form laid out: sections, columns, order and conditional visibility of parameters?

- decides: palantir/docs/foundry/action-types/configure-sections.md:11-11 · docs copy, copied 2026-11-28 · § Configure sections
- decides: palantir/docs/foundry/action-types/configure-sections.md:19-19 · docs copy, copied 2026-11-28 · § Adding a section to an action form
- decides: palantir/docs/foundry/action-types/configure-sections.md:23-23 · docs copy, copied 2026-11-28 · § Adding a section to an action form
- decides: palantir/docs/foundry/action-types/configure-sections.md:31-31 · docs copy, copied 2026-11-28 · § Adding parameters to a section

## `language-action.function-backed-limits`: Do the limits of an action type bind an action backed by a function?

- decides: palantir/docs/foundry/action-types/function-actions-overview.md:25-25 · docs copy, copied 2026-11-20 · § Function-backed actions

## `language-action.function-or-rules`: When should an action type be backed by a function rather than by declarative rules, and what does the function rule bring?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:79-79 · docs copy, copied 2026-11-28 · § Run custom logic with a function
- decides: palantir/docs/foundry/action-types/explore-action-types.md:81-81 · docs copy, copied 2026-11-28 · § Run custom logic with a function
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:49-53 · docs copy, copied 2026-11-28 · § Creating a function-backed action

## `language-action.function-version`: Does a function-backed action follow new versions of its function, and what do auto upgrades risk?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:83-83 · docs copy, copied 2026-11-28 · § Run custom logic with a function
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:63-63 · docs copy, copied 2026-11-28 · § Changing function version
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:69-71 · docs copy, copied 2026-11-28 · § Auto upgrades
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:75-77 · docs copy, copied 2026-11-28 · § Auto upgrades
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:81-81 · docs copy, copied 2026-11-28 · § Security
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:85-85 · docs copy, copied 2026-11-28 · § Breaking changes
- decides: palantir/docs/foundry/action-types/function-actions-getting-started.md:89-89 · docs copy, copied 2026-11-28 · § Provenance
- also: palantir/docs/foundry/functions/version-range-dependencies-for-functions.md:47-49 · docs copy, copied 2026-11-28 · § Permissions and provenance in Actions

## `language-action.inline-edit`: Which action types can back an inline edit, and which submission criteria still hold when inline edits are submitted in bulk?

- decides: palantir/docs/foundry/action-types/inline-edits.md:11-11 · docs copy, copied 2026-12-05 · § Inline edits
- decides: palantir/docs/foundry/action-types/inline-edits.md:23-25 · docs copy, copied 2026-12-05 · § Configuration
- decides: palantir/docs/foundry/action-types/inline-edits.md:29-35 · docs copy, copied 2026-12-05 · § Action type requirements for inline edits
- decides: palantir/docs/foundry/action-types/inline-edits.md:48-51 · docs copy, copied 2026-12-05 · § Workshop inline edits
- decides: palantir/docs/foundry/action-types/inline-edits.md:55-57 · docs copy, copied 2026-12-05 · § Background
- decides: palantir/docs/foundry/action-types/inline-edits.md:58-62 · docs copy, copied 2026-12-05 · § Background
- decides: palantir/docs/foundry/action-types/inline-edits.md:70-70 · docs copy, copied 2026-12-05 · § Invalid inline Actions
- decides: palantir/docs/foundry/action-types/inline-edits.md:70-72 · docs copy, copied 2026-12-05 · § Invalid inline Actions
- decides: palantir/docs/foundry/action-types/inline-edits.md:76-76 · docs copy, copied 2026-12-05 · § Invalid inline Actions
- also: palantir/docs/foundry/action-types/inline-edits.md:79-85 · docs copy, copied 2026-12-05 · § Example: Invalid inline Actions

## `language-action.interface-action-constraint`: Should an object type that implements several interfaces fulfil their action type constraints with one action type or one each?

- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:16-18 · docs copy, copied 2026-11-28 · § Actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:20-20 · docs copy, copied 2026-11-28 · § Actions on interfaces
- decides: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:309-316 · docs copy, copied 2026-11-28 · § Use interface action type constraints to enable automatic discovery of object types supporting object creation
- decides: palantir/docs/foundry/object-link-types/create-ontology-objects-from-gaia.md:330-336 · docs copy, copied 2026-11-28 · § Choose your action type configuration

## `language-action.interface-action-contract`: What does an interface's action type constraint fix for the action types that satisfy it, and what does it leave to each of them?

- decides: palantir/docs/foundry/interfaces/implement-interface.md:58-58 · docs copy, copied 2026-11-28 · § 4. Map action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:15-15 · docs copy, copied 2026-11-28 · § Interface action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:23-23 · docs copy, copied 2026-11-28 · § Interface action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:25-25 · docs copy, copied 2026-11-28 · § Interface action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:55-55 · docs copy, copied 2026-11-28 · § Parameter constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:61-61 · docs copy, copied 2026-11-28 · § Implementing action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:71-77 · docs copy, copied 2026-11-28 · § Implementing action type constraints
- decides: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:109-111 · docs copy, copied 2026-11-28 · § Constraint semantics
- also: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:51-51 · docs copy, copied 2026-11-28 · § Parameter constraints
- also: palantir/docs/foundry/interfaces/interface-action-type-constraints.md:57-57 · docs copy, copied 2026-11-28 · § Parameter constraints

## `language-action.interface-actions`: What can an action type on an interface create, modify, delete or link, and what can it not do?

- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:11-14 · docs copy, copied 2026-11-28 · § Actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:28-28 · docs copy, copied 2026-11-28 · § Using action on interface rules
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:45-49 · docs copy, copied 2026-11-28 · § “Create” actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:57-59 · docs copy, copied 2026-11-28 · § “Modify” actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:79-81 · docs copy, copied 2026-11-28 · § "Create link" actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:92-94 · docs copy, copied 2026-11-28 · § "Delete link" actions on interfaces
- decides: palantir/docs/foundry/action-types/actions-on-interfaces.md:115-119 · docs copy, copied 2026-11-28 · § Limitations of interface action rules
- decides: palantir/docs/foundry/action-types/explore-action-types.md:133-133 · docs copy, copied 2026-11-28 · § Act on interfaces
- also: palantir/docs/foundry/action-types/actions-on-interfaces.md:98-98 · docs copy, copied 2026-11-28 · § Executing actions on interfaces

## `language-action.link-edit`: How does an action or a function create or delete a link of each cardinality?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:69-73 · docs copy, copied 2026-11-28 · § Manage links between objects
- decides: palantir/docs/foundry/action-types/rules.md:22-22 · docs copy, copied 2026-11-20 · § Rules
- decides: palantir/docs/foundry/functions/edits-overview.md:19-19 · docs copy, copied 2026-11-28 · § Link type edits
- decides: palantir/docs/foundry/functions/python-ontology-edits.md:141-151 · docs copy, copied 2026-11-28 · § Declare edited link types
- decides: palantir/docs/foundry/functions/python-staged-writes.md:146-157 · docs copy, copied 2026-11-28 · § Create or delete links
- decides: palantir/docs/foundry/functions/typescript-v2-ontology-edits.md:102-118 · docs copy, copied 2026-11-28 · § Update links
- decides: palantir/docs/foundry/functions/typescript-v2-staged-writes.md:261-299 · docs copy, copied 2026-11-20 · § Object properties
- also: palantir/docs/foundry/action-types/explore-action-types.md:75-75 · docs copy, copied 2026-11-28 · § Manage links between objects

## `language-action.media-upload`: Should an action upload files to a media reference property rather than an attachment, and who controls the media set's access?

- decides: palantir/docs/foundry/action-types/upload-media.md:11-11 · docs copy, copied 2026-11-28 · § Upload media
- decides: palantir/docs/foundry/action-types/upload-media.md:20-20 · docs copy, copied 2026-11-28 · § Upload media
- decides: palantir/docs/foundry/action-types/upload-media.md:22-24 · docs copy, copied 2026-11-28 · § Upload media
- decides: palantir/docs/foundry/action-types/upload-media.md:32-32 · docs copy, copied 2026-11-28 · § Permissions
- decides: palantir/docs/foundry/action-types/upload-media.md:34-36 · docs copy, copied 2026-11-28 · § Permissions
- decides: palantir/docs/foundry/ontology-sdk/java-osdk.md:1185-1203 · docs copy, copied 2026-11-28 · § Upload media
- decides: palantir/docs/foundry/ontology-sdk/java-osdk.md:1229-1229 · docs copy, copied 2026-11-28 · § Media in actions
- also: palantir/docs/foundry/action-types/upload-media.md:13-18 · docs copy, copied 2026-11-28 · § Upload media
- also: palantir/docs/foundry/functions/media.md:98-100 · docs copy, copied 2026-11-28 · § Upload media

## `language-action.notification`: Whom does an action's notification reach, when is it sent, and from which state is its content generated?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:98-100 · docs copy, copied 2026-11-28 · § Notify users when an action is applied
- decides: palantir/docs/foundry/action-types/notifications.md:19-19 · docs copy, copied 2026-11-28 · § Recipients
- decides: palantir/docs/foundry/action-types/notifications.md:37-39 · docs copy, copied 2026-11-28 · § Recipients
- decides: palantir/docs/foundry/action-types/notifications.md:66-71 · docs copy, copied 2026-11-28 · § Content components
- decides: palantir/docs/foundry/action-types/notifications.md:75-77 · docs copy, copied 2026-11-28 · § Content components
- decides: palantir/docs/foundry/action-types/notifications.md:100-103 · docs copy, copied 2026-11-28 · § Maximum recipient limits
- decides: palantir/docs/foundry/action-types/notifications.md:107-112 · docs copy, copied 2026-11-28 · § Content length limits
- decides: palantir/docs/foundry/action-types/notifications.md:116-116 · docs copy, copied 2026-11-28 · § Strict redaction
- decides: palantir/docs/foundry/action-types/notifications.md:120-125 · docs copy, copied 2026-11-28 · § Recipient user accounts
- decides: palantir/docs/foundry/action-types/notifications.md:129-129 · docs copy, copied 2026-11-28 · § Links to newly-created objects
- decides: palantir/docs/foundry/action-types/notifications.md:139-140 · docs copy, copied 2026-11-28 · § Required data access for recipients
- decides: palantir/docs/foundry/action-types/notifications.md:141-143 · docs copy, copied 2026-11-28 · § Required data access for recipients
- decides: palantir/docs/foundry/action-types/permissions.md:65-68 · docs copy, copied 2026-11-28 · § Side effect permissions
- decides: palantir/docs/foundry/action-types/permissions.md:71-71 · docs copy, copied 2026-11-28 · § Side effect permissions
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:101-101 · docs copy, copied 2026-11-28 · § Notification recipients
- decides: palantir/docs/foundry/action-types/set-up-notification.md:38-40 · docs copy, copied 2026-11-28 · § Configure recipients
- also: palantir/docs/foundry/action-types/notifications.md:21-35 · docs copy, copied 2026-11-28 · § Recipients
- also: palantir/docs/foundry/action-types/notifications.md:43-43 · docs copy, copied 2026-11-28 · § Content
- also: palantir/docs/foundry/action-types/notifications.md:147-149 · docs copy, copied 2026-11-28 · § Override and disable email content redaction
- also: palantir/docs/foundry/action-types/set-up-notification.md:42-42 · docs copy, copied 2026-11-28 · § Configure recipients
- also: palantir/docs/foundry/functions/configure-notifications.md:11-11 · docs copy, copied 2026-11-28 · § Configure notifications
- also: palantir/docs/foundry/functions/configure-notifications.md:249-249 · docs copy, copied 2026-11-28 · § Return recipients
- also: palantir/docs/foundry/functions/types-reference.md:1308-1315 · docs copy, copied 2026-11-28 · § Notification

## `language-action.parameter`: What is an action's parameter, what may it carry and reference, and where does its value come from?

- decides: palantir/docs/foundry/action-types/parameter-overview.md:11-11 · docs copy, copied 2026-11-28 · § Parameters
- decides: palantir/docs/foundry/action-types/parameter-overview.md:15-17 · docs copy, copied 2026-11-28 · § Parameters
- decides: palantir/docs/foundry/functions/edits-overview.md:178-178 · docs copy, copied 2026-11-28 · § Optional arrays in function-backed actions
- also: palantir/docs/foundry/action-types/parameter-overview.md:19-19 · docs copy, copied 2026-11-28 · § Parameters

## `language-action.parameter-defaults`: How does an action's parameter get its default value, and does a form fill in the current object by itself?

- decides: palantir/docs/foundry/action-types/getting-started.md:69-70 · docs copy, copied 2026-11-28 · § Add the action to an Object View
- decides: palantir/docs/foundry/action-types/parameters-default-value.md:11-11 · docs copy, copied 2026-11-28 · § Set parameter default value
- decides: palantir/docs/foundry/action-types/parameters-default-value.md:13-13 · docs copy, copied 2026-11-28 · § Set parameter default value
- decides: palantir/docs/foundry/action-types/parameters-default-value.md:17-17 · docs copy, copied 2026-11-28 · § Default value interaction with local variables
- decides: palantir/docs/foundry/action-types/parameters-default-value.md:35-35 · docs copy, copied 2026-11-28 · § Object property default values
- decides: palantir/docs/foundry/action-types/parameters-default-value.md:49-49 · docs copy, copied 2026-11-28 · § Type class prefills
- also: palantir/docs/foundry/action-types/parameters-default-value.md:29-29 · docs copy, copied 2026-11-28 · § Static default value
- also: palantir/docs/foundry/action-types/parameters-default-value.md:45-45 · docs copy, copied 2026-11-28 · § Type class prefills

## `language-action.parameter-dependencies`: How deep should dependencies between an action's parameters go before its form loads slowly?

- decides: palantir/docs/foundry/action-types/parameter-performance-considerations.md:23-23 · docs copy, copied 2026-11-28 · § Performance considerations for parameter configuration
- also: palantir/docs/foundry/action-types/parameter-performance-considerations.md:11-21 · docs copy, copied 2026-11-28 · § Performance considerations for parameter configuration

## `language-action.parameter-filter`: How are the values or objects an action's parameter may take restricted, and whose permissions shape the choices?

- decides: palantir/docs/foundry/action-types/parameters-filter.md:11-11 · docs copy, copied 2026-11-28 · § Filter results of a parameter dropdown menu
- decides: palantir/docs/foundry/action-types/parameters-filter.md:15-15 · docs copy, copied 2026-11-28 · § Multiple choice parameter dropdown menus
- decides: palantir/docs/foundry/action-types/parameters-filter.md:21-21 · docs copy, copied 2026-11-28 · § Object dropdown menus
- decides: palantir/docs/foundry/action-types/parameters-filter.md:35-35 · docs copy, copied 2026-11-28 · § Properties displayed in dropdown menu options
- decides: palantir/docs/foundry/action-types/parameters-filter.md:45-49 · docs copy, copied 2026-11-28 · § Filtering on a property
- also: palantir/docs/foundry/action-types/parameters-filter.md:53-53 · docs copy, copied 2026-11-28 · § Changing the starting object set

## `language-action.parameter-override`: How can an action's parameter change its constraints, visibility or requiredness by condition, and which override wins?

- decides: palantir/docs/foundry/action-types/parameters-override.md:11-11 · docs copy, copied 2026-11-28 · § Overrides
- decides: palantir/docs/foundry/action-types/parameters-override.md:27-27 · docs copy, copied 2026-11-28 · § Override block
- decides: palantir/docs/foundry/action-types/parameters-override.md:33-33 · docs copy, copied 2026-11-28 · § "If" and conditions
- decides: palantir/docs/foundry/action-types/parameters-override.md:37-41 · docs copy, copied 2026-11-28 · § "Then" and overrides
- also: palantir/docs/foundry/action-types/parameters-override.md:13-13 · docs copy, copied 2026-11-28 · § Overrides

## `language-action.property-type-support`: Which property base types can an action edit, as a single value and as an array?

- decides: palantir/docs/foundry/action-types/scale-property-limits.md:41-67 · docs copy, copied 2026-11-28 · § Supported property types
- decides: palantir/docs/foundry/action-types/scale-property-limits.md:69-93 · docs copy, copied 2026-11-28 · § Array property types
- also: palantir/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow.md:149-149 · docs copy, copied 2026-12-05 · § 4. Create an embedding with Functions on Models

## `language-action.revert`: Can an applied action be reverted, for how long, and when does a revert fail?

- decides: palantir/docs/foundry/action-types/action-reverts.md:15-19 · docs copy, copied 2026-11-20 · § Revert or undo actions
- decides: palantir/docs/foundry/action-types/action-reverts.md:40-40 · docs copy, copied 2026-11-20 · § Revert or undo actions
- decides: palantir/docs/foundry/action-types/action-reverts.md:55-60 · docs copy, copied 2026-11-20 · § Revert or undo actions
- also: palantir/docs/foundry/action-types/action-reverts.md:24-33 · docs copy, copied 2026-11-20 · § Revert or undo actions
- also: palantir/docs/foundry/action-types/action-reverts.md:62-67 · docs copy, copied 2026-11-20 · § Undoing a delete action without the revert action toast

## `language-action.rules`: Which rules may one action type combine, and what does each object rule require?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:32-32 · docs copy, copied 2026-11-28 · § Where to configure rules
- decides: palantir/docs/foundry/action-types/explore-action-types.md:58-61 · docs copy, copied 2026-11-28 · § Create and delete objects
- decides: palantir/docs/foundry/action-types/rules.md:24-29 · docs copy, copied 2026-11-20 · § Rules
- decides: palantir/docs/foundry/action-types/rules.md:30-30 · docs copy, copied 2026-11-20 · § Rules
- also: palantir/docs/foundry/action-types/explore-action-types.md:36-48 · docs copy, copied 2026-11-28 · § Choose a rule
- also: palantir/docs/foundry/action-types/function-actions-overview.md:17-23 · docs copy, copied 2026-11-20 · § Function-backed actions
- also: palantir/docs/foundry/action-types/rules.md:31-35 · docs copy, copied 2026-11-20 · § Rules
- also: palantir/docs/foundry/action-types/rules.md:39-44 · docs copy, copied 2026-11-20 · § Values and parameters
- also: palantir/docs/foundry/action-types/rules.md:70-70 · docs copy, copied 2026-11-20 · § Invalid combinations
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:132-138 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs

## `language-action.scenario-only`: How can an action be allowed in a scenario but refused on the main Ontology?

- decides: palantir/docs/foundry/ontology/overview-ontology-scenario.md:46-49 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/action-types/submission-criteria.md:54-65 · docs copy, copied 2026-11-20 · § Execution context

## `language-action.schedule-build`: What does an action's schedule rule start, and are the action's edits applied before or after the build?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:104-106 · docs copy, copied 2026-11-28 · § Trigger a build
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:11-11 · docs copy, copied 2026-11-28 · § Trigger schedule build
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:13-13 · docs copy, copied 2026-11-28 · § Trigger schedule build
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:17-17 · docs copy, copied 2026-11-28 · § Configure a schedule rule
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:21-21 · docs copy, copied 2026-11-28 · § Configure a schedule rule
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:27-27 · docs copy, copied 2026-11-28 · § Permissions
- decides: palantir/docs/foundry/action-types/trigger-schedule-build.md:29-31 · docs copy, copied 2026-11-28 · § Permissions
- also: palantir/docs/foundry/action-types/trigger-schedule-build.md:35-37 · docs copy, copied 2026-11-28 · § Track build progress

## `language-action.side-effects`: When do an action's side effects run, and what happens to the action's edits when a side effect fails?

- decides: palantir/docs/foundry/action-types/permissions.md:59-63 · docs copy, copied 2026-11-28 · § Side effect permissions
- decides: palantir/docs/foundry/action-types/permissions.md:65-69 · docs copy, copied 2026-11-28 · § Side effect permissions
- decides: palantir/docs/foundry/action-types/side-effects-overview.md:16-19 · docs copy, copied 2026-11-28 · § Side effects
- also: palantir/docs/foundry/action-types/side-effects-overview.md:11-14 · docs copy, copied 2026-11-28 · § Side effects

## `language-action.struct-parameter`: How must an action set a struct property: through which parameter, with which field mapping, defaults and constraints?

- decides: palantir/docs/foundry/action-types/actions-on-structs.md:15-15 · docs copy, copied 2026-11-28 · § Struct parameters
- decides: palantir/docs/foundry/action-types/actions-on-structs.md:23-27 · docs copy, copied 2026-11-28 · § Defining actions on struct properties
- decides: palantir/docs/foundry/action-types/actions-on-structs.md:37-41 · docs copy, copied 2026-11-28 · § Default values for struct parameter fields
- decides: palantir/docs/foundry/action-types/actions-on-structs.md:47-51 · docs copy, copied 2026-11-28 · § Constraints on struct parameter fields
- decides: palantir/docs/foundry/action-types/actions-on-structs.md:55-62 · docs copy, copied 2026-11-28 · § Limitations
- decides: palantir/docs/foundry/action-types/explore-action-types.md:137-137 · docs copy, copied 2026-11-28 · § Map a struct property in a rule

## `language-action.submission-criteria`: What may an action's submission criteria check, and how do they relate to the permission to edit?

- decides: palantir/docs/foundry/action-types/inline-edits.md:72-72 · docs copy, copied 2026-12-05 · § Invalid inline Actions
- decides: palantir/docs/foundry/action-types/submission-criteria.md:15-17 · docs copy, copied 2026-11-20 · § Submission criteria
- decides: palantir/docs/foundry/action-types/submission-criteria.md:23-25 · docs copy, copied 2026-11-20 · § Submission criteria
- decides: palantir/docs/foundry/action-types/submission-criteria.md:77-77 · docs copy, copied 2026-11-20 · § Operators
- also: palantir/docs/foundry/action-types/submission-criteria.md:30-30 · docs copy, copied 2026-11-20 · § Submission criteria
- also: palantir/docs/foundry/action-types/submission-criteria.md:38-42 · docs copy, copied 2026-11-20 · § Current user
- also: palantir/docs/foundry/action-types/submission-criteria.md:48-48 · docs copy, copied 2026-11-20 · § Parameter
- also: palantir/docs/foundry/action-types/submission-criteria.md:105-105 · docs copy, copied 2026-11-20 · § Value
- also: palantir/docs/foundry/action-types/submission-criteria.md:114-121 · docs copy, copied 2026-11-20 · § Value

## `language-action.webhook`: Should an action's call to an external system be a writeback webhook or a side effect, and what does it pass?

- decides: palantir/docs/foundry/action-types/explore-action-types.md:89-92 · docs copy, copied 2026-11-28 · § Call an external system with a webhook
- decides: palantir/docs/foundry/action-types/explore-action-types.md:91-91 · docs copy, copied 2026-11-28 · § Call an external system with a webhook
- decides: palantir/docs/foundry/action-types/set-up-webhook.md:24-24 · docs copy, copied 2026-11-28 · § Steps
- decides: palantir/docs/foundry/action-types/set-up-webhook.md:32-32 · docs copy, copied 2026-11-28 · § Steps
- decides: palantir/docs/foundry/action-types/set-up-webhook.md:44-44 · docs copy, copied 2026-11-28 · § Steps
- decides: palantir/docs/foundry/action-types/webhooks.md:19-33 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/action-types/webhooks.md:45-51 · docs copy, copied 2026-11-20 · § Side effect webhooks
- decides: palantir/docs/foundry/action-types/webhooks.md:56-64 · docs copy, copied 2026-11-20 · § Side effect webhooks
- also: palantir/docs/foundry/action-types/rules.md:65-66 · docs copy, copied 2026-11-20 · § Invalid combinations
- also: palantir/docs/foundry/action-types/set-up-webhook.md:40-40 · docs copy, copied 2026-11-28 · § Steps
- also: palantir/docs/foundry/action-types/webhooks.md:13-15 · docs copy, copied 2026-11-20
- also: palantir/docs/foundry/action-types/webhooks.md:142-142 · docs copy, copied 2026-11-20 · § Side effect webhooks
- also: palantir/docs/foundry/action-types/webhooks.md:198-204 · docs copy, copied 2026-11-20 · § Side effect webhooks
- also: palantir/docs/foundry/action-types/webhooks.md:209-209 · docs copy, copied 2026-11-20 · § Side effect webhooks
