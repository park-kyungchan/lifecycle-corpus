---
title: "Get Access Requirements"
source_url: "https://www.palantir.com/docs/foundry/api/v2/filesystem-v2-resources/resources/get-access-requirements/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# Get Access Requirements

`GET /api/v2/filesystem/resources/{resourceRid}/getAccessRequirements`

Operation: `v2.getAccessRequirements`

Returns a list of access requirements a user needs in order to view a resource. Access requirements are
composed of Organizations and Markings, and can either be applied directly to the resource or inherited.


Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:filesystem-read`.

Content as served (endpoint), as JSON: palantir/raw/api-json/docs/foundry/api/v2/filesystem-v2-resources/resources/get-access-requirements.json
