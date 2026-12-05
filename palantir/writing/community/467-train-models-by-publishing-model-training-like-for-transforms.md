---
title: "Train models by publishing \"model training\" like for transforms?"
source_url: "https://community.palantir.com/t/467"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "12e6d5787ffed0217b09bc0c98d80bca3089acf02cc1461dd1c8189fa67ac9a9"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Train models by publishing "model training" like for transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-20T07:02:15.365Z updated=2024-06-20T07:02:15.365Z -->

In Code workspace, in a Jupyter code notebook, I can publish a given dataset output as a “Transform output”, which makes my python code to execute like a normal transform, in the background, to produce the output dataset that I want.

Does the same exist for model training ?

Can I publish a model training as a “transform” and run that in the background instead of in my user’s code workspace instance ?

Also, as that’s the goal, if the data volume is too high and the build too slow, should I use code repository instead ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-20T13:29:22.477Z updated=2024-06-20T13:29:22.477Z -->

Hey @user, it is currently not possible to publish a model as a transform output in code workspaces. We are working on adding support for this, and it should be available in the next few weeks.

In terms of data volume being too high, its really up to how much compute resources you allocate to the code workspace.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-15T20:25:09.011Z updated=2024-07-15T20:25:33.270Z -->

Posting back, this is now supported! [See the documentation for details](https://www.palantir.com/docs/foundry/code-workspaces/training-models/#transforms)
