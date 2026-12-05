---
title: "View start transactions differ for input dataset (solve without turning into snapshot build)"
source_url: "https://community.palantir.com/t/5195"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a17d26b29531fde68d0e7b3f959f6490705649b936f95d48882afc783fd9fa35"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# View start transactions differ for input dataset (solve without turning into snapshot build)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-06T13:59:10.935Z updated=2025-10-06T15:53:28.620Z -->

Hi all, I have a dataset that fails to build because the start transactions differ for the incremental transforms, making the starting transactions inconsistent. I think this is because of the deleted transactions. How can I go about fixing this without turning it into a snapshot build (due to our retention policy on this data)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-10-06T17:56:50.511Z updated=2025-10-06T17:56:50.511Z -->

Hey @user could you tell us more about how did you got into this state? Did you rollback some of the transactions and do any logic changes in between?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-10-06T23:12:17.109Z updated=2025-10-06T23:12:17.109Z -->

A stakeholder was ingesting their xml files through the data connection and through our parsing pipelines. It looks like they deleted two transactions a few days ago so I think that might be causing the mismatch of starting transactions.
