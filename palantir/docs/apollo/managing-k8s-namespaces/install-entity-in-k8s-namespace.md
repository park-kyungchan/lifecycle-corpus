---
title: "Documentation | Managing Kubernetes namespaces > Install an Entity in a Kubernetes namespace"
source_url: "https://www.palantir.com/docs/apollo/managing-k8s-namespaces/install-entity-in-k8s-namespace/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Install an Entity in a Kubernetes namespace

To learn about installing an Entity on an Environment, refer to [Adding and managing Entities](/docs/apollo/managing-entities/add-and-edit-entities/).

In the **K8s namespace** dropdown, select the desired namespace to install the Entity into. This value cannot be changed after the Entity has been created. If you do not have your own namespaces created yet, you can refer to [Create and delete a Kubernetes namespace](/docs/apollo/managing-k8s-namespaces/create-delete-k8s-namespace/) to create one.

![Select Kubernetes namespace during entity installation](/docs/resources/apollo/managing-k8s-namespaces/select-k8s-namespace-during-entity-installation.png)

The same Product can be installed into multiple namespaces within the same Environment as separate Entities with different names.
