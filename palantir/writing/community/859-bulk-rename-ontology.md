---
title: "Bulk Rename Ontology"
source_url: "https://community.palantir.com/t/859"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fbd6ab95eb08cb6d8cf4887a8f468ef36bb6b99c4879aa5a7352721105f78f51"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Bulk Rename Ontology

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-29T10:11:38.644Z updated=2024-07-29T10:11:38.644Z -->

Hey!

We are looking to rename all the objects packaged in the marketplace product. Currently the object have [Marketplace] prefix, we want to rename it to [Org]. In addition we would like to change some specific words in the names and APIs e.g. Material → ItemAre there some bulk rename capabilities?

What does renaming APIs break FOOs, links, anything else?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-29T10:58:14.086Z updated=2024-07-29T10:58:14.086Z -->

Hey! We have some basic bulk renaming capabilities for object types in the Ontology Manager app.

If you go to “Object types” tab and select multiple object types, you should see a “Rename” button:

[![Screenshot 2024-07-29 at 11.53.38 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/74a6436580f55f8a19d3e0269b33c5266a449b17_2_690x171.png)Screenshot 2024-07-29 at 11.53.38 AM1057×262 21.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/74a6436580f55f8a19d3e0269b33c5266a449b17.png)

If you press it, you should see a dialog with a basic find/replace workflow (supports plain text matching or regex):

![Screenshot 2024-07-29 at 11.52.09 AM](https://canada1.discourse-cdn.com/palantir/original/1X/8f438ca7bff22e12137d83a7f7a9cfa848755696.png)

We don’t have bulk renaming capabilities for API names as changing API names is a braking change that could break existing OSDK, Functions, etc.
