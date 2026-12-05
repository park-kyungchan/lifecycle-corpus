---
title: "Generating LLM summaries of Quiver Charts/Dashboards"
source_url: "https://community.palantir.com/t/4464"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7a2e43ff991c221c8ecd1e30427978d30907a738a5a168123146ac67a0cb7176"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Generating LLM summaries of Quiver Charts/Dashboards

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-11T11:26:27.065Z updated=2025-07-11T11:27:19.951Z -->

Hi everyone, does anyone know of an easy way to use an LLM to automatically summarize a chart/quiver dashboard being shown on a Workshop/Notepad template?

I’m thinking that it would be trivial enough if there was a way to export the chart as an image variable, and pass that on to a VLM to do the summarization, but I’m not very sure how to do that.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-03T01:48:27.638Z updated=2025-10-03T01:48:27.638Z -->

Just bumping this as I’m curious if you ended up solving this. Being able to generate such a summary would be great! Brainstormed this a bit… maybe you could get the image to save to a media reference somehow, and then pass that in to a vision model?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-10-15T17:48:07.413Z updated=2025-10-15T17:48:27.738Z -->

Hey [user], didn’t end up following this thread in the end, but I’m wondering if you could do this by programmatically generating a chart as a png via matplotlib/seaborn, then saving it to a media set and passing that to an LLM
