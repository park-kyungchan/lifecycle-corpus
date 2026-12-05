---
title: "Hosting PDF articles in public-facing Slate page"
source_url: "https://community.palantir.com/t/3609"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4c8d7d6ce3fe55e55ce40871900fbea1e4da268810b37a0216e781aef04755e9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Hosting PDF articles in public-facing Slate page

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-21T15:06:24.099Z updated=2025-04-21T15:06:24.099Z -->

Hi, I have a usecase where a customer would like to host a public-facing slate page that summarizes and shares information about a project they are doing in Foundry. One feature they would like is to host news articles in PDF forms that will be available in a list that a user can click on to preview them. Is this possible with external slate if I (as I suspect), can’t reference a mediaset within Foundry?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-21T16:48:20.260Z updated=2025-04-21T16:48:20.260Z -->

It is currently not possible to read data from Foundry in Public Slate. See the [Limitations](https://www.palantir.com/docs/foundry/slate/applications-types/#limitations) section of the Slate documentation. Any data necessary for a Public Slate application needs to be embedded in the application itself.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-22T10:02:47.184Z updated=2025-04-22T10:02:47.184Z -->

Thanks, so in this case is there a way to embed a PDF *within* a slate doc so it is only stored in the doc and not a backing dataset or mediaset?
