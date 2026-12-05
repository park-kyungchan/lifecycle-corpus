---
title: "Documentation | CEL policies specification > Overview"
source_url: "https://www.palantir.com/docs/apollo/cel-policies/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# CEL policies

Apollo uses [Common Expression Language (CEL)](https://cel.dev/) policies to determine who must approve a change request before it can be applied.
When a change request is opened, Apollo evaluates all enabled policies for the space and uses the results to set reviewer requirements.

CEL is an open-source standard to write policies embedded within applications, used by many other platforms across the industry, including [Kubernetes ↗](https://kubernetes.io/docs/reference/using-api/cel/) and Google Cloud. The CEL language has a straightforward syntax that is similar to the expressions in C, C++, Java, JavaScript, and Go. To get started with CEL, refer to their [language definition ↗](https://github.com/cel-expr/cel-spec/blob/master/doc/langdef.md).

## Evaluation model

Policies run at the level of individual Entity changes, not at the level of the change request as a whole. A change request that modifies two Entities produces two separate policy evaluations and can produce different reviewer requirements for each.

All enabled policies are evaluated against each input. The reviewer requirements they produce are combined with AND semantics, meaning every requirement from every policy must be satisfied before a change can be approved.

If a policy does not apply to a given change, it must return `no_op()`. This signals that the policy has no opinion on that change and its result is discarded. Other policies continue to be evaluated normally. If all enabled policies return `no_op()` for a given change, Apollo returns an error.

## Policy structure

A policy consists of:

* An **expression string** that must return a result such as `approve()`, `reject()`, `no_op()`, or `require_role()`. See [Response types](/docs/apollo/cel-policies/cel-functions/) for the full list.
* Optional **named variables**, each defined with a name, type, and value. Variables are referenced in the expression using `{{ policyVariable.variableName }}` placeholders, which are replaced with the configured value before evaluation. This allows administrators to configure a policy without modifying its expression.

## Input fields

The following fields are available in every policy expression.

| Field | Type | Description |
|-------|------|-------------|
| `type` | string | The change type, such as `CREATE_ENTITY` or `UPDATE_ENTITY`. See [Change type API reference](/docs/apollo/cel-policies/input-types/). |
| `author` | object | The user who opened the change request. Has `username` (string) and `teams` (set of strings) fields. |
| `onBehalfOf` | object | Present when a service account opens the change request on behalf of another user. In this case, `author` contains the service account and `onBehalfOf` contains the actual requester. Same structure as `author`. Absent otherwise. |
| `editors` | set | The usernames of users who edited the change request after it was opened. Each entry is a string. |
| `metadata` | map | Internal change request metadata. Pass this directly to predicate functions such as `is_trusted_module_request` and `is_trusted_import_request`. |
| `request` | object | Type-specific request data. Available fields depend on the change type. See [Change type API reference](/docs/apollo/cel-policies/input-types/). |
| `diff` | map | A sparse map of fields that changed. Only changed fields are present; removed fields have value `"<<unset>>"`. |
| `referencedResources` | map | Resources associated with the change, keyed by resource name. Available keys depend on the change type. See [Change type API reference](/docs/apollo/cel-policies/input-types/). |
| `createdAt` | timestamp | The time at which the change request was opened. |
| `now` | timestamp | The current time at which the policy is being evaluated. |

## Example

The following expression auto-approves Entity config updates from a configurable list of trusted authors and requires operator approval for all other authors. The list is defined as a variable named `trustedAuthors` (type `STRING_LIST`) so it can be maintained without modifying the expression:

```
type == "UPDATE_ENTITY" ? (
  author.username in {{ policyVariable.trustedAuthors }}
    ? approve("Change authored by a trusted team member.")
    : require_role(referencedResources.installation.rid, "entity:operator", "Operator approval required.")
) : no_op()
```

For more examples, see [Examples](/docs/apollo/cel-policies/examples/).
