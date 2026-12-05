---
title: "Documentation | Getting started > Install a Release"
source_url: "https://www.palantir.com/docs/apollo/apollo-getting-started/introduction-install/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Install a Release into your Environment

In this task, you will install the Release that you created in the [previous step](/docs/apollo/apollo-getting-started/introduction-products/) into your connected Spoke Environment(s).

1. Navigate to your Environment page and choose **⊕ Install helm charts** from the **Actions** dropdown.
2. Make the following selections in the **Install helm-charts** dialog:
   * Product: Select `nginx` or your own Helm chart from the dropdown.
   * Name: Leave the default value.
   * K8s namespace: Enter `default`.
   * Release channel subscription: Choose `RELEASE` from the dropdown.
   * Supported versions: Select the field and choose the highest available version.
3. Select **Add** when you are finished. The Apollo Orchestration Engine is now evaluating the relevant Environment and Product constraints to determine whether it can install the Release. Since you have not set any such constraints, the installation will begin immediately.
4. Open your Environment’s **Activity** tab, which contains a searchable, immutable log of all upgrades, downgrades, and configuration changes in your Environment over time. The Nginx Product version you selected will appear at the top as **Completed** or **In progress**, and eventually **Completed**.
5. Once the Release installation has completed, open your Environment’s **Entities** tab. The Product you installed now appears as a row alongside the Spoke Control Plane services. You can verify that the installation is successful when the service reports as `Healthy` and `Up to date`, as shown in the example below (version numbers may vary).

![New products will show up as an entity in your environment](/docs/resources/apollo/apollo-getting-started/intro_publish_2.png)

This Nginx Release is now being managed as an installed service in your Environment. You can repeat this process for other Helm charts.

**Next → [Recall a Release](/docs/apollo/apollo-getting-started/introduction-recall/)**
