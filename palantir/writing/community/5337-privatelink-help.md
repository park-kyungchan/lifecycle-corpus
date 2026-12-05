---
title: "PrivateLink Help"
source_url: "https://community.palantir.com/t/5337"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2f3eb7a0f70ef9d8648b83263d94b89bcef36827249c91fcaa39502d137f8747"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# PrivateLink Help

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-28T14:41:08.654Z updated=2025-10-28T15:21:24.289Z -->

Hi! I’m trying to establish a private network connectivity from a storage account to foundry. Currently the storage is on public network with OIDC connection to foundry. I wanted to allowlist foundry in the azure storage container, but it is on the same Azure region as the enrollment, and therefore I need a PrivateLink according to the OneLake and Azure Blob docs. The PrivateLink settings in control panel are grayed out on our enrollment. Trying to follow the instructions in the PrivateLink docs. Is this what I need? And how do I get this GUID:

> *Palantir will provide you with your Foundry enrollment’s Private Link Alias. The alias is usually in the following form: `ingress-privatelink.<GUID>.<REGION>.azure.privatelinkservice`*

Thanks!
