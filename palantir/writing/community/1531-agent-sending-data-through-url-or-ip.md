---
title: "Agent sending data through URL or IP?"
source_url: "https://community.palantir.com/t/1531"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d7862eb21513cc12ccbc0b255e77d38279d9e5fd8c4547a03a8267f02fa67a99"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Agent sending data through URL or IP?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-14T09:29:04.545Z updated=2024-10-14T09:29:04.545Z -->

How does the agent “phone home” to send the data?

Is it a URL or IP address?

If it’s using a URL, is the customer supposed to have that in their DNS or falls back to the public DNS like 8.8.8.8?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-14T16:22:56.475Z updated=2024-10-14T16:22:56.475Z -->

The Agent uses the Foundry Domain name (DNS) when connecting back to Foundry. A customer should configure their networking and firewall rules to allow egress from their network to the Foundry domain over port 443 (HTTPS). If the customer does not support configuring egress rules using domain names, they will instead need to allow-list each of the public IP addresses corresponding to the domain name. They can use a tool like `nslookup` to find those public IP addresses.
