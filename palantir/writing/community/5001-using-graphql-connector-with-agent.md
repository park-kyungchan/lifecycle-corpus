---
title: "Using GraphQL Connector with Agent"
source_url: "https://community.palantir.com/t/5001"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "892ab462f1caa8934018cfb6290bd846cac6d5a20a1336ee2061a9447c86cf78"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Using GraphQL Connector with Agent

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-09T17:57:26.100Z updated=2025-09-09T17:57:26.100Z -->

I’m working with the GraphQL data connector for the first time and want to make sure I understand the steps. I have an agent set up within a customer network, and I’ve set up a GraphQL connector using that agent  to hit the GraphQL endpoint.

Naively I thought I could just go to “Explore source” and see a bunch of data to sync. But seems like things aren’t that simple.

Questions:

(1) Do I have to download and install the JDBC driver somewhere? Or is that driver already backing the data connector?

(2) How will I use the data connector to actually get data? It seems like batch syncs are the way to go, but I’m not sure how to get sources to actually appear under the “Explore source” tab.

Any docs for the typical workflow here (GraphQL connector + agent)?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-12-10T14:17:58.038Z updated=2025-12-10T14:17:58.038Z -->

I found that the easiest solution was to use a REST connector and just pass the GraphQL query as a payload to that. Not elegant, but it works.
