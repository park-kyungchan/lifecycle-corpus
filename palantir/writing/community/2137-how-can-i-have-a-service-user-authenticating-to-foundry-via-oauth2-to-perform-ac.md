---
title: "How can I have a service user authenticating to Foundry via OAuth2 to perform actions via webhook?"
source_url: "https://community.palantir.com/t/2137"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9ab9a66fb3687b5fe86aad41016071b5ee88438768826813b3fc24588901284b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I have a service user authenticating to Foundry via OAuth2 to perform actions via webhook?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-09T14:58:48.252Z updated=2024-12-09T16:23:55.811Z -->

I would to have in Foundry:

- An Action that triggers a webhook

- This webhook will perform an API Call to Foundry to perform something

- This webhook will be executed as a service user, and not the actual user calling the API

Question: How to set this up ?

To my understanding:

- I can create a Third party application in Developer Console, which will get me a service user, which I can grant access to specific resources/etc.

- I can create an outbound application to store the Oauth2 credentials (client id/client secret) so that I can use this “authentication mechanism” in a Data Connection source

- I can create a REST data connection source which users the outbound application credentials to execute the API calls

- I can then create a webhook on this source

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/2/29cfdd550dddf05ada04e9a0c4a6b204a7833cd2_2_689x382.png)image1106×613 47.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/2/29cfdd550dddf05ada04e9a0c4a6b204a7833cd2.png)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-12-09T15:10:43.220Z updated=2024-12-09T15:15:16.138Z -->

There is a simpler way, described in the section “Build a Webhook that performs the client credentials handshake”

https://www.palantir.com/docs/foundry/data-connection/webhooks-reference/#client-credentials-grant

Note: the url to get the token will be /multipass/api/oauth2/token

In short, one can setup a secret on the source with the client_id/client_secret, and perform one API call more in the chain of webhooks, that first performs the Oauth call to get a valid token:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/652ac75b1e77d8bf67550b69d6a425eb837fadfe_2_478x499.png)image593×619 41.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/652ac75b1e77d8bf67550b69d6a425eb837fadfe.png)
