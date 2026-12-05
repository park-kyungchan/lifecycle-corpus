---
title: "What happens to the data in a branch when I delete the branch in Code Repositories?"
source_url: "https://community.palantir.com/t/823"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9dac854d947608b9a5f6ba4f61192fd79e7542cd543854228a2526e04bef07fb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# What happens to the data in a branch when I delete the branch in Code Repositories?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-24T09:14:35.112Z updated=2024-07-24T09:14:35.112Z -->

I am wondering what happens to the previously-built data on a branch when I delete that branch in Code Repositories.

I have created a branch called `testing` and built a few datasets on that branch. I then decided to delete it from the Code Repositories app with the

![image](https://canada1.discourse-cdn.com/palantir/original/1X/c90306a24396b19e24e101b07685664b0ae0b165.png) button.

I noticed that if I navigate to the dataset and switch to the `testing` branch, data from transactions built on this branch still exist. How long will this data be kept for?

Additionally, I noted that tabular dataset outputs are retained but file based outputs are not. I couldn’t find anything in the documentation referring to this behaviour - is this expected?

Thanks!

*There are no custom retention policies configured for our namespace.*

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-24T11:37:07.363Z updated=2024-07-24T11:37:07.363Z -->

> I noticed that if I navigate to the dataset and switch to the testing branch, data from transactions built on this branch still exist. How long will this data be kept for?

Looking at [this](https://www.palantir.com/docs/foundry/retention/overview/) documentation it seems like default retention policies are 30 days.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-24T13:01:14.355Z updated=2024-07-24T13:01:42.716Z -->

Thanks!

I am still unclear, since I found this [part of the docs](https://www.palantir.com/docs/foundry/retention/policy-execution/)

> By default, retention policies will never delete transactions that are in the latest view of any branch.

In this case, it sounds like data on branches won’t be processed by retention?
