---
title: "Configuring an internal Webhook for Monitoring Views"
source_url: "https://community.palantir.com/t/2659"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "edab841eec2d922ee0f78d299e11c0270496b1042953af84fe4d26a5a7a22576"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Configuring an internal Webhook for Monitoring Views

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-27T19:16:29.389Z updated=2025-01-27T19:30:56.719Z -->

I’d like to use the [Webhook integration in Monitoring Views](https://www.palantir.com/docs/foundry/maintaining-pipelines/sending-alerts-to-external-systems) to hit a Webhook in Foundry, and I’m struggling to configure the appropriate egress (ingress?) policies to allow this. The endpoint would be one-direction (only from the monitoring view to the webhook, users should not be able to call it) and would not need to be accessible from outside of the Foundry environment. What would the network policy, source, and webhook need to look like in order to allow this internal(ish) integration?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-01-27T19:33:11.327Z updated=2025-01-27T19:33:11.327Z -->

You would want to configure a source that would be your foundry instance (i.e. .palantirfoundry.com). You would then want to allow egress to this domain on port 443. Your webhook would then be built on this data connection source.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-27T22:12:41.051Z updated=2025-01-27T22:12:41.051Z -->

This solved it, my issue ended up being not with the egress policy but with the endpoint I was configuring in the webhook. I had in my head that webhooks were similar to AWS’s API Gateway, but they don’t actually create endpoints, they just allow you to call existing endpoints. Once I updated my webhook to point to one of the public APIs, in this case the [Apply Action](https://www.palantir.com/docs/foundry/api/ontologies-v2-resources/actions/apply-action#examples) endpoint, it worked correctly
