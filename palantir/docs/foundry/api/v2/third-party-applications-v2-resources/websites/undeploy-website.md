---
title: "Undeploy Website"
source_url: "https://www.palantir.com/docs/foundry/api/v2/third-party-applications-v2-resources/websites/undeploy-website/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Undeploy Website

`POST /api/v2/thirdPartyApplications/{thirdPartyApplicationRid}/website/undeploy`

Operation: `v2.undeployWebsite`

Remove the currently deployed version of the Website.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `third-party-application:deploy-application-website`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/third-party-applications-v2-resources/websites/undeploy-website.json
