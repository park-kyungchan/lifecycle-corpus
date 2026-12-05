---
title: "What are the ingress IPs of my Foundry instance?"
source_url: "https://community.palantir.com/t/101"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "de3251fe82e3dacc70c7e4e8ca2d6f164d538a730a9de850e833080d1d18dbd6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What are the ingress IPs of my Foundry instance?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-16T17:23:00.095Z updated=2024-04-16T17:27:38.957Z -->

I want to know which IPs I need to whitelist to go from my corporate network to my Foundry instance. As we have strict firewall rules, we need to know which IPs Foundry is served on so that we can whitelist them.

e.g. when I download an agent, I want to know which IP I need to whitelist so that the curl command from the box on which I download the agent, to Foundry, work.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-16T17:42:23.997Z updated=2024-04-16T17:42:23.997Z -->

By default your Foundry instance is accessible through a Load Balancer over a publicly routable set of IPs. Those are the IPs you need to allowlist for egress in your corporate firewall - the only port used is 443 (HTTPS).

This set of IPs doesn’t change. The easiest way to obtain it is to query Public DNS for the A records corresponding to your Foundry instance URL (e.g. `myfoundry.palantirfoundry.com`) via online tools such as [MxToolbox](https://mxtoolbox.com/DNSLookup.aspx) or via command line tools such as `nslookup` (Windows) or `dig` (MacOS/Linux).

Since you mentioned downloading an agent, you also need to make sure that the egress IP of the server you’re downloading the agent to, is covered by the ingress allowlist in the Control Panel of your Foundry instance.

There’s one caveat: If your Foundry instance has been configured to be accessed exclusively through a private network connection (such as a Private Link Endpoint), then the ingress IPs are the private IPs of the PLE inside your private network. In this case, you’ll need to either use this existing PLE, or contact your Palantir representative to assist in creating an additional PLE in the network you wish to access Foundry from.
