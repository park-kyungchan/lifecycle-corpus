---
title: "Can Hosted application perform API calls to other URLs?"
source_url: "https://community.palantir.com/t/527"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d97e582c6213bc5314375b178911b93101992b2805e60db21bed49153fe3a0a8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Can Hosted application perform API calls to other URLs?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-26T07:21:50.186Z updated=2024-06-26T07:21:50.186Z -->

I’m hosting an application on Foundry via the [OSDK Application hosting](https://www.palantir.com/docs/foundry/ontology-sdk/deploy-osdk-application-on-foundry/).

I want to hit a website that I have a data connection with.

Can I perform API call from this frontend OSDK Application, to a given URL that is not Foundry ? Do I need to setup egresses ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-26T08:45:03.345Z updated=2024-06-26T08:45:03.345Z -->

The standard browser tools apply such as Content Security Policy (CSP) for connecting to different origins from the browser. In particular, the `connect-src` directive controls whether certain APIs such as `fetch` are allowed to connect to an origin.

By default, OSDK applications deployed on Foundry are served with a CSP that only allows for loading resources from the subdomain and the main Foundry domain itself. This can be configured specifically for the subdomain for the application ([docs](https://www.palantir.com/docs/foundry/ontology-sdk/deploy-osdk-application-on-foundry/#content-security-policy)).

Note that this is different from configuring the CSP for Foundry itself which may be used for example to allow embedding resources into Foundry ([docs](https://www.palantir.com/docs/foundry/administration/embed-foundry-externally/#update-the-content-security-policy)).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-26T11:26:46.691Z updated=2024-06-26T11:26:46.691Z -->

If you want to fetch external data in your application, and do not want to change the CSP, you can use [webhooks](https://www.palantir.com/docs/foundry/data-connection/webhooks-overview/) to connect to external sources, and call them from your application instead. This way your application is keeping all calls within the foundry domain.
