---
title: "Can I stop automatic builds following deployment/upgrade?"
source_url: "https://community.palantir.com/t/1604"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "18b45bb377ea39d02bf3f2dbb4bda1b187ef6db7f7cc4d1010e08b7bca87ec38"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Can I stop automatic builds following deployment/upgrade?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-22T07:01:55.079Z updated=2024-10-22T07:01:55.079Z -->

I’d like to build my data only when the pipeline is triggered and not when it’s upgraded.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-22T08:16:33.066Z updated=2024-10-22T08:16:33.066Z -->

> to build my data only when the pipeline is triggered and not when it’s upgra

Hey @user, could you add a bit more details: are you talking not about a schedule but potentially a marketplace deployment…?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-22T09:12:14.050Z updated=2024-10-22T09:12:14.050Z -->

Hello - Yes, I’m talking about marketplace. Whenever a marketplace installation is upgraded, the datasets are rebuilt. However, I only want them to be rebuilt when I trigger them with an actual schedule.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-22T12:12:41.576Z updated=2024-10-22T12:12:41.576Z -->

Hi @user it is currently not supported to remove builds from an install or upgrade request.

As inputs can change across upgrades, this is motivated by ensuring that all data across all outputs are consistent.

I hope that clarifies things.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2025-05-15T13:54:24.523Z updated=2025-05-15T13:54:24.523Z -->

Hi @user ,

It is possible to configure the build settings for a given product version in DevOps whilst packaging, such that builds are skipped during the install step - see screenshot below available in the “Datasets” tab in a DevOps draft.

Note there are still some exceptions where builds are absolutely required for the install to succeed such as when using object storage V1.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/d/daff4ad4f2c6502d313112ee8daf2f492c5049fc_2_690x144.png)image1992×418 40 KB](https://canada1.discourse-cdn.com/palantir/original/2X/d/daff4ad4f2c6502d313112ee8daf2f492c5049fc.png)

Hope this helps!
