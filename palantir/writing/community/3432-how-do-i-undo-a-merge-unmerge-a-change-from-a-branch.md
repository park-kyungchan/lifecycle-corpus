---
title: "How do I undo a merge / unmerge a change from a branch?"
source_url: "https://community.palantir.com/t/3432"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "81e979bbdb0fc8e3e0f39e7caafe600003f3bc30479566845be9696a446e4e73"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I undo a merge / unmerge a change from a branch?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-07T21:40:18.976Z updated=2025-04-07T21:40:18.976Z -->

I’ve recently merged a series of changes from my Foundry Branch. Is it possible to undo the merge or unmerge those changes?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-07T21:42:56.021Z updated=2025-04-07T21:42:56.021Z -->

Currently, there is not a consolidated solution to undo a merge via the branching app. In som applications, you have the ability to revert the resource to a previous version. So you could “undo” your merge by iterativelty reverting the versions.

**Workshop**:

Within Workshop, clicking the version underneath the module name provides the Versions dialog were you can select the desired version to revert to:

[![image (41)](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bb6b91841fcaf08d422c1b33ef15070f2a51a15b_2_517x347.jpeg)image (41)1920×1290 97.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bb6b91841fcaf08d422c1b33ef15070f2a51a15b.jpeg)

**Pipeline Builder:**

Within Pipeline Builder, on the history tab, you can select the desired version to reset to:

[![2025-04-07_16-14-12](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1e4358bb8ff564fc8b13017817caa9890fc56446_2_441x375.jpeg)2025-04-07_16-14-121920×1630 95.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1e4358bb8ff564fc8b13017817caa9890fc56446.jpeg)

**Ontology Manager:**

Ontology Manager does not provide a one-click revert option at this time, but you can in the History tab to identify the changes and manually revert by making the reverse changes.

[![image (40)](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/b3523a53db3af3ee0872927be048429abe50a4f3_2_517x320.png)image (40)2960×1832 425 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/b3523a53db3af3ee0872927be048429abe50a4f3.png)
