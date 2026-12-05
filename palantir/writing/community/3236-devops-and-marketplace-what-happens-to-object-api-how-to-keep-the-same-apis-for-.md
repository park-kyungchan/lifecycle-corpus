---
title: "Devops and Marketplace - What happens to Object API ? How to keep the same APIs for different deployment?"
source_url: "https://community.palantir.com/t/3236"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "338b29cc6ba1c5ed64aaefc2ee0ab77003b1a3c576cb4c1dbb2aa67ef1044306"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Devops and Marketplace - What happens to Object API ? How to keep the same APIs for different deployment?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-03-20T16:56:27.505Z updated=2025-03-20T17:00:15.293Z -->

I have an Ontology, with a Developer Application/osdk on top.

I want to perform API calls towards this Ontology.

The project, including its objects and developer console application/osdk were packaged in Marketplace and redeployed in a second Project.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/36c3a4f14c3eeef0dc3e46a5e5e942a562586744_2_690x273.png)image1490×590 71.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/36c3a4f14c3eeef0dc3e46a5e5e942a562586744.png)

I want to have an external system that can plug to the ontology of Project 1 or Project 2 in a smooth way.

Questions:

1. What happens to the APIs name generated on the Objects Types when they are marketplaced and deployed a second time (within the same Ontology) ? What stays the same and what changes ?

2. How can I point to one vs the other from my external application ?

For 1. to my understanding, if there is no conflict, the API will stay the same (which means that deploying the object in a different ontology will yield the same API names, but in the same ontology will generate different API names, for example, to avoid conflicts) - Is that correct ?

The underlying use case and goal is to have 2 set of Objects (dev and prod) and be able to switch from one to the other without (any ?) code change from downstream application.
