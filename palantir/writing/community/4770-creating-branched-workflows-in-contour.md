---
title: "Creating Branched Workflows in Contour"
source_url: "https://community.palantir.com/t/4770"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7b222dfe11c856402ff3ebed3e324edfc4af3a36d0be00b08b70b98ae070fd83"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Creating Branched Workflows in Contour

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-13T14:31:11.356Z updated=2025-08-13T14:31:27.770Z -->

is there a way to create branches in Contour? not branched dataset but rather say multiple users want to work on the same contour file and be able to merge . split between their analysis. If not, what is the best work around for this in the Contour landscape?I have suggested Pipeline Builder, but user really love Contour as it allows him to do his analysis → charts → dashboard in a quick fashion.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-18T13:29:23.942Z updated=2025-08-18T13:29:23.942Z -->

Contour does currently not support branching.

A workaround would be to create seperate boards within the same contour or create copies of the same contour.

Alternatively you could use pipeline builder, if you goal is to do data transformations, as it supports branching.
