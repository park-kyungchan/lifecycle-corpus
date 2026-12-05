---
title: "Documentation | Managing Changes > Required Approvers"
source_url: "https://www.palantir.com/docs/apollo/managing-changes/required-approvers/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Required approvers

Apollo determines the reviewers required for a change request using CEL policies. Each space has a set of enabled policies that are evaluated when a change request is opened. The results determine who must approve before the change is applied.

Apollo provides default policies for each space that cover standard approval behavior. Space administrators can view and modify these policies in **Space Settings** to customize approval requirements for their space.

For details on the available policy functions and change types, see the [CEL policies specification](/docs/apollo/cel-policies/overview/).
