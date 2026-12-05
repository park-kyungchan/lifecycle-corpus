---
title: "Connection to HTTP REST Source or/and TCP source"
source_url: "https://community.palantir.com/t/1742"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3affc04a97f707ae0cedc01033589d080f566ac1d4b5c0e1b008fb3f7e6f8091"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Connection to HTTP REST Source or/and TCP source

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-04T09:34:19.927Z updated=2024-11-04T09:34:29.704Z -->

I have an On-prem system I want to connect to, but this system is serving data only over HTTP.

I did setup an agent, activated Proxy runtime, and now I want to hit an HTTP endpoint and a TCP endpoint, which are not running over SSL.

How can I do this ?

The “REST Source” only allows me to specify an HTTPS endpoint.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-04T14:30:12.301Z updated=2024-11-04T14:30:12.301Z -->

Unfortunately, there is currently no native support for HTTP over the Agent Proxy runtime. However, there is a non-ergonomic way to do plain HTTP in external transforms by using the “create_socket” method.

You need to use the [external_systems decorator](https://www.palantir.com/docs/foundry/data-integration/external-transforms-source-based/) and then you can call `source.create_socket(<target host>, <target port>)` which will create a raw TCP socket to the destination server. This socket can then be used to manually send and receive the raw HTTP bytes.
