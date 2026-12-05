Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/concepts.json, palantir/index/decisions.jsonl, palantir/index/routes.jsonl and palantir/index/conflicts.jsonl; do not edit it by hand.

# Engine: security (`engine-security`)

How the Engine enforces the Language's security on every read and every write, for users, services and agents alike.

Each decision: its routes as `role: path:a-b · class · § the heading the lines are under`. decides: the docs passage that decides it; also: a passage that adds to it; said: what a talk said (a talk, never documentation), the latest first. Read only those lines; cite `path:a-b`. A route whose lines a known conflict touches is followed by that conflict: every value with its lines, date and class,
  which value is current and why; the conflicts of this cell close the map.

## `engine-security.downstream`: Does object security still protect data once it is read out: exports, SDK outputs, an LLM's writes?

- decides: palantir/docs/foundry/action-types/notifications.md:139-140 · docs copy, copied 2026-11-28 · § Required data access for recipients
- decides: palantir/docs/foundry/action-types/permissions.md:24-24 · docs copy, copied 2026-11-28 · § Apply action
- decides: palantir/docs/foundry/action-types/read-write-authorizations.md:40-40 · docs copy, copied 2026-11-28 · § Mandatory marking guarantees
- decides: palantir/docs/foundry/functions/permissions.md:75-77 · docs copy, copied 2026-12-05 · § Object loading permissions
- decides: palantir/docs/foundry/logic/blocks.md:46-48 · docs copy, copied 2026-11-28 · § Tools
- decides: palantir/docs/foundry/logic/overview.md:27-31 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/object-permissioning/managing-object-security.md:30-32 · docs copy, copied 2026-11-28 · § Object and property security policies
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:17-19 · docs copy, copied 2026-12-05 · § Object and property security policies
- decides: palantir/docs/foundry/ontology-sdk/overview.md:32-33 · docs copy · § OSDK benefits

## `engine-security.extended-function`: May a function call actions or hold a longer-lived token, and who allows it to?

- decides: palantir/docs/foundry/functions/functions-settings.md:15-18 · docs copy, copied 2026-12-05 · § Extended function execution
- decides: palantir/docs/foundry/functions/functions-settings.md:22-22 · docs copy, copied 2026-12-05 · § Extended function execution
- decides: palantir/docs/foundry/functions/functions-settings.md:34-34 · docs copy, copied 2026-12-05 · § Functions allowed to execute with extended capabilities
- decides: palantir/docs/foundry/functions/functions-settings.md:38-38 · docs copy, copied 2026-12-05 · § Projects allowed for installing extended functions via Marketplace
- decides: palantir/docs/foundry/functions/marketplace-functions.md:35-39 · docs copy, copied 2026-11-28 · § Extended function execution requirements
- decides: palantir/docs/foundry/functions/permissions.md:79-89 · docs copy, copied 2026-12-05 · § Extended function execution

## `engine-security.function-client-scope`: Which scopes does the platform client given to a function hold, and what can it not read once the function is published?

- decides: palantir/docs/foundry/functions/platform-sdk.md:92-103 · docs copy, copied 2026-12-05 · § Client permissions
- decides: palantir/docs/foundry/functions/platform-sdk.md:106-108 · docs copy, copied 2026-12-05 · § Client permissions

## `engine-security.llm-function-identity`: Under whose permissions does an LLM function run: the running user's or its project's?

- decides: palantir/docs/foundry/logic/core-concepts.md:50-50 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/logic/execution-mode-settings.md:11-15 · docs copy, copied 2026-11-28 · § Execution mode settings
- decides: palantir/docs/foundry/logic/execution-mode-settings.md:19-23 · docs copy, copied 2026-11-28 · § Project-scoped execution
- also: palantir/docs/foundry/logic/blocks.md:44-44 · docs copy, copied 2026-11-28 · § Tools

## `engine-security.materialization`: How do security policies hold when an object type's data is materialized to a dataset?

- decides: palantir/docs/foundry/object-edits/materializations.md:72-72 · docs copy, copied 2026-11-28 · § Restricted view materialization options
- decides: palantir/docs/foundry/object-edits/materializations.md:78-82 · docs copy, copied 2026-11-28 · § Restricted view materialization options
- decides: palantir/docs/foundry/object-edits/materializations.md:88-88 · docs copy, copied 2026-11-28 · § Materializing datasets from restricted views
- decides: palantir/docs/foundry/object-edits/materializations.md:102-102 · docs copy, copied 2026-11-28 · § Materializing datasets from restricted views
- decides: palantir/docs/foundry/object-edits/materializations.md:112-114 · docs copy, copied 2026-11-28 · § Materializing datasets from restricted views
- decides: palantir/docs/foundry/object-edits/materializations.md:118-132 · docs copy, copied 2026-11-28 · § Materializing datasets from restricted views
- decides: palantir/docs/foundry/object-edits/materializations.md:138-142 · docs copy, copied 2026-11-28 · § Materializing datasets from restricted view restrictions
- decides: palantir/docs/foundry/object-link-types/mandatory-control-properties.md:110-110 · docs copy, copied 2026-12-05 · § Validations
- decides: palantir/docs/foundry/object-permissioning/object-security-policies.md:132-148 · docs copy, copied 2026-12-05 · § Compare user markings to constant markings
- decides: palantir/docs/foundry/object-permissioning/ontology-permissions.md:67-74 · docs copy, copied 2026-11-28 · § Classification-based access controls (CBAC)
- also: palantir/docs/foundry/getting-started/foundry-platform-summary-llm.md:126-126 · docs copy, copied 2026-12-05 · § Foundry platform summary for LLMs

## `engine-security.runtime`: Is security checked at run time on every read, tool call and agent action, derived values included?

- decides: palantir/docs/foundry/functions/permissions.md:71-73 · docs copy, copied 2026-12-05 · § Object loading permissions
- decides: palantir/docs/foundry/ontology/derived-properties.md:71-77 · docs copy, copied 2026-11-20
- decides: palantir/docs/foundry/ontology/why-ontology.md:67-79 · docs copy, copied 2026-11-20 · § Security
