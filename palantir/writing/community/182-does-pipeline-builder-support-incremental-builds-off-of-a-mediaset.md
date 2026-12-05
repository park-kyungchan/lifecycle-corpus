---
title: "Does pipeline builder support incremental builds off of a mediaset?"
source_url: "https://community.palantir.com/t/182"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8f41501350c9b00f45fd88da9b77954bed6e605307ce0e8e0fbf02e09059e3c8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Does pipeline builder support incremental builds off of a mediaset?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-01T23:01:46.213Z updated=2024-05-01T23:01:46.213Z -->

Can I configure PB so that if I upload 1 more pdf to a mediaset of pdfs, it’ll process just the new pdf and not the whole set?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-02T21:05:12.324Z updated=2024-05-02T21:05:33.985Z -->

This currently is not supported in Pipeline Builder

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-07-15T21:39:51.156Z updated=2024-07-15T21:39:51.156Z -->

@user that’s correct for PDF’s and media sets although there is active work going on right now to support it.

If you’re talking about incremental functionality in general though, you can currently do incremental builds in pipeline builder: https://www.palantir.com/docs/foundry/building-pipelines/create-incremental-pipeline-pb/
