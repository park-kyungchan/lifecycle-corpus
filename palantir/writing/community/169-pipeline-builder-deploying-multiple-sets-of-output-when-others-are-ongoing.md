---
title: "Pipeline Builder deploying multiple sets of output when others are ongoing"
source_url: "https://community.palantir.com/t/169"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b8d77178efa7953d7a21e3105658429fa51c9085eeafe3e6f35840fd5ac4e572"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Pipeline Builder deploying multiple sets of output when others are ongoing

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-04-29T17:52:39.904Z updated=2024-04-29T17:52:39.904Z -->

I came across a pipeline builder bottleneck on if you’re deploying 1 set of output, it seems that you can’t start another deployment simultaneously until the 1st set of outputs complete. Do you know if there’s a way around this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-29T18:25:26.868Z updated=2024-04-29T18:25:26.868Z -->

Just to clarify are you talking about when you:

1. Deploy the pipeline

2. Make edits to the pipeline

3. Save those edits and deploy again but this deployment won’t run in parallel/it’s bottlenecked by the first deploy you did?

If so, can you cancel the first deployment and then run the newest deployment?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-29T19:23:56.556Z updated=2024-04-29T19:23:56.556Z -->

Specifically, the sequence of events are:

1. I deploy a multi-output pipeline with not all of the outputs, only some of the outputs

2. I wish to deploy the other outputs as well (because it was requested)

3. However, this is not possible when the other outputs are in mid-deployment

Yes I can cancel the first deployment then run the newest deployment, but then we’d have to re-wait for the previous outputs. However, these take 30+ minutes on the highest build configurations and earlier today was over an hour, so strong preference towards not re-starting.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-04-29T19:48:09.318Z updated=2024-04-29T19:48:09.318Z -->

Gotcha, currently there isn’t a way around this as our backend’s deployment state machine doesn’t support simultaneous deployments (at least from the same branch)

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-04-29T20:25:20.221Z updated=2024-04-29T20:25:20.221Z -->

Got it. No worries - thanks for clarifying
