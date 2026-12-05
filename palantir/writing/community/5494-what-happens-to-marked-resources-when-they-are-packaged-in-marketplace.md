---
title: "What happens to marked resources when they are packaged in marketplace?"
source_url: "https://community.palantir.com/t/5494"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f5afc57397c1fb714bae03e2ad88fe9299d30725f6c6be5d0732d384f6b9e5d9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What happens to marked resources when they are packaged in marketplace?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-20T17:30:36.198Z updated=2025-11-20T17:30:36.198Z -->

I have a resource (dataset, etc.) marked with a specific marking. I will package it via devops in a marketplace product. This product will then get installed in another project. What happens with the markings ? Will they be used as inputs ? Removed ? Conserved ? What if I want the same marking on installation ? Another one ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-20T17:31:09.463Z updated=2025-11-20T17:33:22.895Z -->

When you package a resource (dataset, repo, etc.) into a Marketplace product, the markings (security tags) on that resource are NOT automatically preserved in the packaged product or installation. Instead, the marking is effectively “removed” during packaging and installation, unless you take explicit steps to re-apply or parameterize it.

From a security standpoint, packaging and installation is equivalent to “moving resources”.

- During packaging, the markings on the dataset are removed. This requires the user to have the permission to “declassify” on the markings, unless the store is also marked with the same markings.

- During installation, the markings on the store are removed. This also requires “declassify” on the markings, unless the install location is also marked with the same markings.

If you don’t have enough permissions, you will see errors like “NotAuthorizedToDeclassify”.

For some resource types (e.g. transforms with stop_propagating/stop_requiring), Marketplace will surface marking inputs during installation, and you can map them to markings on the target stack.

For resources where marketplace does not surface the marking as an input at install time. You must manually re-apply the marking after installation. Upgrades won’t remove manually applied markings.
