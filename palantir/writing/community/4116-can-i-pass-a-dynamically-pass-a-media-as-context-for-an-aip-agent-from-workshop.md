---
title: "Can I pass a dynamically pass a media as context for an AIP Agent from Workshop?"
source_url: "https://community.palantir.com/t/4116"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "403b284fbaf315259881ca9f66a77da4eccd4f2482b231c207ac72ef7acaace2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I pass a dynamically pass a media as context for an AIP Agent from Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-05T16:07:22.942Z updated=2025-06-05T16:07:22.942Z -->

I have an application where users can a select objects. Those objects are linked to medias.

I want the current selected object’s media to be passed to an agent (dynamically, so if the object selected change, the media would change too).

Is it possible to pass a media dynamically to an AIP Agent from Workshop ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-05T18:17:31.440Z updated=2025-06-05T18:17:31.440Z -->

How are your objects linked to the media? Is the media reference a property on the object? Or is the media reference contained in a different object type that’s linked to the initial object type?

As long as you have the contents of the media as a property on some object type, you can definitely do this! First, I would set up an object set application state variable on your agent in AIP Agent Studio. Then in Workshop I would set up the AIP Interactive Widget and configure the object set application variable to take in the user’s filtered object set. Now, back in AIP Agent Studio, you can configure ontology context (under retrieval context) to take in a variable input. That variable will be the object set application variable you created in Step 1.

Once your agent has ontology context configured with a variable object set, then it can use the contents of the media (as long as their content is on the object type) as context in each response. Let me know if you need any other help with this and I can send some screenshots walking through the flow.
