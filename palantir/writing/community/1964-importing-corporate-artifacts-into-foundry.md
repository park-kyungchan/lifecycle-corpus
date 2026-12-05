---
title: "Importing corporate artifacts into Foundry"
source_url: "https://community.palantir.com/t/1964"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c3f2101714837ce9c6b60bc52400356b257974d7296af4408f77e03291a1f1ae"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Importing corporate artifacts into Foundry

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-21T18:04:49.240Z updated=2024-11-21T18:04:49.240Z -->

Hi all, I have a large number of internal repositories/libraries/artifacts that I’d like to use in Palantir. Aware that we can use Artifact repositories to upload individual artifacts, but was wondering if there is any guidance on best practices for bringing in an entire group of dependencies (if for example I have 100 internal artifacts dependent on one another) all at once.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-01-23T08:20:44.520Z updated=2025-01-23T08:22:33.637Z -->

More specifically, as an example, could a JForg artifact store be proxied in Foundry ?

It’s only possible on certain Enterprise environments, and you should reach out to your Palantir representative.

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2025-05-22T13:03:02.634Z updated=2025-05-22T13:03:14.789Z -->

So an alternative workflow here is to create an “artifact repository” and upload the artifacts of your choice (conda, dockers, etc.) to it, even programatically. API calls are described in Platform.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0b162e9a9e47f73694080865d270088d56b62b4e_2_690x164.png)image1818×434 49.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0b162e9a9e47f73694080865d270088d56b62b4e.png)

See https://www.palantir.com/docs/foundry/code-repositories/publish-artifact/

However, still, “linking to your external artifact store” is not self-service today and requires your Palantir representative help. ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)
