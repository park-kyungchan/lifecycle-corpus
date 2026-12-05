---
title: "Transform Json Live Deployment"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/live-deployments/transform-json-live-deployment/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Transform Json Live Deployment

`POST /api/v2/models/liveDeployments/{liveDeploymentRid}/transformJson`

Operation: `v2.transformJsonLiveDeployment`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Performs inference on the live deployment.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-execute`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/models-v2-resources/live-deployments/transform-json-live-deployment.json
