---
title: "Documentation | Getting started > Next steps"
source_url: "https://www.palantir.com/docs/apollo/apollo-getting-started/introduction-next-steps/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Next steps

Congratulations on completing the Apollo introduction guide. You now have one or more Environments connected to the Apollo Hub with the Apollo Spoke Control Plane installed alongside multiple Releases of various open source Helm charts. You have created one or more promotion pipelines for your open source products and subscribed your Environments to receive Releases at various points in that pipeline. Finally, you have added Product and Environment maintenance windows as a constraint on Apollo’s autonomous deployment orchestration. Now what?

Below are some advanced Apollo workflows:

* [Connect your scanning solution](/docs/apollo/managing-vulnerabilities/vulnerability-scanning/) to periodically run scans of your containers and execute recall strategies if vulnerabilities are found.
* Connect your monitoring/telemetry solution so you can review its messages directly in Apollo.
* Add sophistication to your Release pipeline through custom [labels](/docs/apollo/managing-labels/product-release-labels/) that reference scans, telemetry, or other external services as conditions for Release promotion.
* Integrate with your identity provider to improve login and group assignment processes.
