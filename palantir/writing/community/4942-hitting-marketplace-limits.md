---
title: "Hitting Marketplace Limits"
source_url: "https://community.palantir.com/t/4942"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "769d5a8738a4a876fbf23e6c99b7d7a0dc11f58ced0bf76526da3911ac3dad6d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 6 regular posts); usernames omitted."
---
# Hitting Marketplace Limits

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-09-02T15:47:30.753Z updated=2025-09-02T17:18:01.612Z -->

hi everyone,

has anyone try to package repos / projects way beyond the existing market place limits or have experience with slicing up their workflows so its packagable? Currently, we have some goliath workflow that is hitting the marketplace limit beyond what product is capable of supporting in the short term. Please let me know and thank you!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-09-02T17:54:35.400Z updated=2025-09-02T17:54:35.400Z -->

Oh, how about slicing a Code Repo. Say I have a repo with multiple datasets (i.e. 250+) and I want to create two packages of 125 each give or take.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-09-02T18:16:15.315Z updated=2025-09-02T18:16:15.315Z -->

I agree with that. The problem I’m running into right now is when Packaging Product 3 (Code Repo) in this scenario, I’m hitting the market place size limitation.

For example, let’s assume I’m working in a vacuum Product 3 (Code Repo), which consists of 300 output datasets, have no further linked product. It also ingest 500 input datasets. I have hit the limit of input shape if I try to package all of this specific Code Repo at once. The current input shape size limit is 10k while the output shape is 5k. Shape is a combination of dataset columns, monitors, schedules, etc.

So then, I need to splice Product 3 into two pieces, 3a and 3b. 3a and 3b will now each consist of the first 150 output datasets and the associated 250 input datasets. This now package successfully.

Curious if there are any experience with

1.) How did you do the initial splicing of the code repo? Currently, the only support is to click through individual output datasets and watch devops fetch the list of input datasets needed. Can we make this easier? say, select individual folders inside Code Repo, that then add all the output datasets of transforms within that folder?

2.) Once we splice it, how do we piece it back together. In the perfect world, sure we successfully splice it and there are no dependencies between each datasets within the same repo. This isn’t always true through.
