---
title: "How can I expose a dashboard to users that are not onboarded on Foundry?"
source_url: "https://community.palantir.com/t/1792"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "89063089fad8dde0658f09cecb31d760d89036f36237f95d07693efacd13fab0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I expose a dashboard to users that are not onboarded on Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-07T17:25:47.155Z updated=2024-11-07T17:25:47.155Z -->

I have a Dashboard, with some metrics, that I want to expose to users that don’t have Foundry account.

They wouldn’t necessarily need to take actions, but we can’t onboard those users on Foundry as they are not part of the same organization.

I know one solution would be to create a dedicated organization, connect it to the SAML of the organization of those users, but this is very heavy and requires platform admin level changes.

Creating an application that would use OSDK as an intermediate layer (with a service user) would be an alternative, but this requires to host the website outside of Foundry, if I’m not mistaken.

Is there a simpler way to expose this dashboard (e.g. a Workshop, a Slate, …) to non-Foundry users ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-07T17:47:29.242Z updated=2024-11-07T17:47:48.759Z -->

You might be able to use Slate public applications:

[https://www.palantir.com/docs/foundry/slate/applications-types/#public-applications](https://www.palantir.com/docs/foundry/slate/applications-types/#public-applications)
