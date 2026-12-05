---
title: "Documentation | Managing Labels > Overview"
source_url: "https://www.palantir.com/docs/apollo/managing-labels/overview/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Overview

You can use **labels** to tag resources in Apollo with important details, such as the type of infrastructure of an Environment, the component of an Entity in your application, or to denote that a Product Release has been scanned.

Labels are defined as key-value pairs and have the following components:

* **Label ID:** A unique identifier for the label. The label ID has an optional prefix and a label name, which are separated by the `/` character. For example, `com.palantir.apollo/label-name` and `label-name` are both valid label IDs.
* **Label value:** This field contains information that corresponds to the label ID. For example, a label ID `infra` can have the value `aws`, `azure`, and more.

Apollo supports labels for the following resource types:

* [Entities](/docs/apollo/managing-labels/entity-labels/)
* [Environments](/docs/apollo/managing-labels/environment-labels/)
* [Product Releases](/docs/apollo/managing-labels/product-release-labels/)
* [Teams](/docs/apollo/managing-labels/team-labels/)

This section will walk through the workflows related to labels and how to leverage these workflows to get the most out of Apollo.
