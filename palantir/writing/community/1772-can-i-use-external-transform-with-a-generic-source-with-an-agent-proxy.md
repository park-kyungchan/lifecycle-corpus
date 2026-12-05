---
title: "Can I use External Transform with a Generic Source with an Agent Proxy?"
source_url: "https://community.palantir.com/t/1772"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7e1f29633c0a7baa10dfe05b7f848ea4149502db4f5cf19ef8bb690856b68f1d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Can I use External Transform with a Generic Source with an Agent Proxy?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-06T12:00:17.905Z updated=2024-11-06T12:30:05.249Z -->

I would like to use a source-based external transform, through an Agent Proxy, to some on-prem system. It’s not a REST API, but a JDBC/ODBC connection, hence use sockets behind the hood to connect to the source system.

Is it possible to use external transform with a Generic source, to use it via the Agent proxy ?

It seems I can limit what the agent can access by using the agent allowlist

https://www.palantir.com/docs/foundry/data-connection/agent-proxy-runtime/#agent-allowlist-local-file

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-13T20:59:59.387Z updated=2024-11-13T20:59:59.387Z -->

You can use the Agent Proxy with the Generic Source and there will be no network security enforcement unless you opt in to the allowlist specified in Foundry or in the local file as you indicated.

The way you would have to use it is via the “create_socket(<target_host>, <target_port>” method on the Source in external transforms.

We are working towards adding the ability to transparently network via the Agent Proxy (so you will be magically tunneled into the Agent’s network), but currently the only way to use it outside of the REST API Source is to manually handle sockets.
