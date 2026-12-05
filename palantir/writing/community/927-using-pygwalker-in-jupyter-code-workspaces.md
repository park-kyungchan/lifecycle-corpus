---
title: "Using PyGWalker in Jupyter Code Workspaces"
source_url: "https://community.palantir.com/t/927"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2dba150aaba900314d3792d5b1eeb16a838a3f1bb81cda80208b70593f276e3c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Using PyGWalker in Jupyter Code Workspaces

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T02:41:37.040Z updated=2024-08-05T02:41:37.040Z -->

I’d like to use [PyGWalker](https://github.com/Kanaries/pygwalker) in Code Workspaces. I tried the below code:

```
!mamba install -y -q pygwalker

from foundry.transforms import Dataset

flights = Dataset.get("flights").read_table(format="pandas")

import pygwalker as pyg

pyg.GlobalVarManager.set_privacy("offline")

walker = pyg.walk(flights)

```

But I get stuck on “Loading Graphic-Walker UI…” as below.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b46cd873c836af61e92423139e4fbf76f0df9a13_2_689x183.png)image1223×326 30.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b46cd873c836af61e92423139e4fbf76f0df9a13.png)

Is there a way to get this to work?
