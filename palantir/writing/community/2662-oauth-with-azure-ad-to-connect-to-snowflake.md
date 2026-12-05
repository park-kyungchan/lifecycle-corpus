---
title: "Oauth with Azure AD to connect to Snowflake"
source_url: "https://community.palantir.com/t/2662"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a6cc512ecb79ee0966d2172ad144ddb133852c4cbc7302fd0f6c8c3b447423de"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 12 regular posts); usernames omitted."
---
# Oauth with Azure AD to connect to Snowflake

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-28T04:51:09.885Z updated=2025-01-28T04:51:09.885Z -->

Hello,

Is it possible to connect Foundry to Snowflake using Azure AD as the authentication service, i.e. obtain a token from Azure AD, and use this token to connect to Snowflake?

Thanks,

Dimitri

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-01-29T03:51:48.935Z updated=2025-01-29T04:09:46.808Z -->

Thanks @user @user.

In short, our customer would like to set up a direct integration between Foundry and Snowflake using Virtual Tables, and would like to use their AAD instance to manage access, roles and permissions for our user in Snowflake, in line with their existing processes.

My understanding is that the OAuth option that comes out of the box offers to basically use Foundry as the authentication service and does not provide the option to use an existing third party authentication service such as AAD – is my understanding correct?

The idea of writing our own OAuth flow in Foundry is probably our best bet here – thank you for the code sample. I will try to obtain more details from them about which AAD endpoint we would use and what their policy is in terms of token expiration, which will inform how frequently we should run the external transform. Let me know if you’d like any additional clarification.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-01-31T05:24:11.033Z updated=2025-01-31T05:24:11.033Z -->

@user your code sample is using “PASSWORD” as the secret name for the Snowflake token but I get a SecretNamesDoNotExist error. Do you know what name the token exists under?

---

<!-- post 10 group=Palantirians admin=False moderator=False created=2025-02-04T23:27:52.649Z updated=2025-02-04T23:27:52.649Z -->

@user @user unfortunately Snowflake does not let me login via username/password using the token as the password – this workaround might work for Postgres but not for Snowflake as far as I can tell… Am I out of options?
