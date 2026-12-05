---
title: "How are markings propagating from resources to Product and Store?"
source_url: "https://community.palantir.com/t/270"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f881439248737a2946871539559a23575bf13d5a46d013ea91e934111aed7722"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How are markings propagating from resources to Product and Store?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-27T15:42:58.445Z updated=2024-05-27T15:42:58.445Z -->

I’m packaging some resources as a marketplace product via dev-ops to deploy those via Marketplace.

Assuming I have a dataset stored in a project belonging to Org A, with a marking “Marking B”.

I package this dataset as a product in a store.

How are the Marking affecting the source dataset going to propagate to the Product and the Store ?

Will the users need access to a specific Marking to access the store ? Install the product ? Access the resources on the product is installed ?

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-06-13T10:20:53.599Z updated=2024-06-13T10:20:53.599Z -->

Markings are currently not propagated to Product and Store. Effectively, packaging and installation remove all markings.

Packaging and installation is treated as moving the resource – for packaging, it’s moving to the store; for installation, it’s moving to the install location.

For packaging, the markings on the dataset are removed. This requires remove markings permissions on what markings are used unless the store is also marked with the same markings.

For installation, the markings on the store are removed. This also requires remove markings permissions on what markings are used, unless the install location is also marked with the same markings.
