---
title: "Why do API calls of service users (via Developer Console) don't work ? (Permissions missing or empty response)"
source_url: "https://community.palantir.com/t/6162"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-03-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "711c06e92ad0c19f6c36381fdfee9f325248f1a92d9920ae80684e3a513842f3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Why do API calls of service users (via Developer Console) don't work ? (Permissions missing or empty response)

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-03-09T12:49:49.110Z updated=2026-03-09T12:49:49.110Z -->

I’ve setup an application in Developer Console, which created a service user. This service user has some permissions over some object, but when I try to perform an API call with it, it returns an empty response or an “unauthorized” response.

Why ? What is the configuration I need to make this API call to work ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-03-09T12:49:53.442Z updated=2026-03-09T12:55:09.625Z -->

The permissions of the service users depends on the configuration of the developer console application.

There are 3 level of permission control:

- The application scope : This is defined in the Developer Console configuration itself. It defines if the service user has any “scope” defined, or if once authenticated, it has access to the whole platform (like a standard user).

If the service user is “unscoped” then it there is no additional control:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/c/c69dd2c4eee64ddb1b308599dca30dd72735e210_2_690x290.png)image1213×510 23.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/c/c69dd2c4eee64ddb1b308599dca30dd72735e210.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3f99991a1311256acd1cf36a3199eb9b7cb8fcd8_2_690x155.png)image1410×318 14.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3f99991a1311256acd1cf36a3199eb9b7cb8fcd8.png)

If the service user is scoped, then there are further controls. (see OAuth scope just below)

- 

The OAuth Scope: This is defined in the Developer Console app, and defines the resources that it can access: projects, ontology resources, type of Platform APIs (Ontology, datasets, etc.)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/8/8b06a41ec6636dc72c1af01587a8ef2f7311c590_2_690x235.png)image1161×396 25.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/8/8b06a41ec6636dc72c1af01587a8ef2f7311c590.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4c3c0a631ccd4baebd9dc95acaddcf42041cc071_2_690x96.png)image1124×157 7.45 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4c3c0a631ccd4baebd9dc95acaddcf42041cc071.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/d68e897b37b5492e91ba11f028cb30ad0631245e_2_690x322.png)image1146×536 49.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/d68e897b37b5492e91ba11f028cb30ad0631245e.png)

- 

The Authorization time scope: when you resolve the client_id/client_secret for a token, you can request a particular scope (list of operations), like `scope = ['someservice:someperms', ... ] `

Note: what you can find in Control panel doesn’t apply to service users, but applies to the user OAuth-ing via this application.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f9cdbe9afae0285980c9d76638f356515aa29844_2_565x500.png)image716×633 51.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f9cdbe9afae0285980c9d76638f356515aa29844.png)

Now, what are the restrictions that applies on a given token, depending on the configuration …

- The application scope is “scoped”

  - OAuth scope is defined

    - Authorization time scope is defined

      - ==> you get a token with the intersection of the OAuth and Authorization scopes

    - Authorization time scope is not defined

      - ==> you get a token with the OAuth scope

  - OAuth scoped is not defined

    - Authorization time scope is defined

      - ==> you get a token with the Authorization scope only

    - Authorization time scope is not defined

      - ==> you get a token with NO scope. This token can’t be used to perform valid API calls.

- The application scope is “unscoped”

  - ==> No limit on the token. Like if I were to generate my own token.

See https://www.palantir.com/docs/foundry/developer-console/application-scopes#application-scopes for more details
