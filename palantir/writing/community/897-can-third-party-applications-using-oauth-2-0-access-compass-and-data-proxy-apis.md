---
title: "Can third party applications using OAuth 2.0 access compass and data-proxy APIs?"
source_url: "https://community.palantir.com/t/897"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "29d5a7fad3ccdee94391c0b890b03d5e5b32209db088dc17dfaab622702d364d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can third party applications using OAuth 2.0 access compass and data-proxy APIs?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-01T08:15:42.613Z updated=2024-08-01T08:15:42.613Z -->

I have set up a third party application using OAuth 2.0 flow and have a bearer token grant there. However I am failing to return any results from compass/api/resources?path={redacted}.

The result returns an empty 204, where my user token returns the results that I expect. Also, using Foundry JDBC driver using these credentials is able to access the datasets in the location in {redacted}

Is there an expilicit access control grant that I need to give in order to use the compass/api/resources API. Same question for foundry-data-proxi/api/dataproxy/datasets/{rid}/views/{branch}/{file-path}

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-01T08:26:30.908Z updated=2024-08-01T08:26:43.921Z -->

In the case of setting up the OAuth 2 grant, either it is set up to be granted a full user scope, defined at setup time or it requires the right scope to be negotiated in order to be able to either browse datasets using that API or download files from a dataset from Foundry data proxy.

Documentation for how to achieve scope negotiation can be found [here](https://www.palantir.com/docs/foundry/platform-security-third-party/writing-oauth2-clients/#authorization-code-grant) - particularly step 2.  Both APIs require specific scopes to be negotiated in order to return a result
