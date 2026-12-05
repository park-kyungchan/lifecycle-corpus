---
title: "How can I reference the index of my sub-container in a Slate repeating container?"
source_url: "https://community.palantir.com/t/447"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-17"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5fcb0d5fdd63168d473a61f6472cf1a732d35d6f60dc46898b6b6339f65ea3fa"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I reference the index of my sub-container in a Slate repeating container?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-17T16:38:36.220Z updated=2024-06-17T16:38:36.220Z -->

Hey,

I have a Slate where I want to repeat a container N times, where N is the number of objects I load in a Query. I’m able to have my container repeat by supplying the count of the list of objects:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/6d0a5fb84ccb4e37e56bfc050713c83390fb03e3_2_690x373.png)image2338×1264 196 KB](https://canada1.discourse-cdn.com/palantir/original/1X/6d0a5fb84ccb4e37e56bfc050713c83390fb03e3.png)

However, I’m unable to reference which object each sub-container should render in the definition of the container. My hope was that the sub-container would get a counter “i” from the parent repeating container, but I was unable to find such a variable. Does one exist and/or are there other ways to do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-17T20:17:05.897Z updated=2024-06-17T20:17:05.897Z -->

The child Container widget of the Repeating Container Widget has an `index` property that can be accessed via Handlebars which should provide the index of the current Repeating Container.

In the provided example, the index can be accessed via:

`{{w_container_2.index}}`
