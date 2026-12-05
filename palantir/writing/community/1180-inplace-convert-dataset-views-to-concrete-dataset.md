---
title: "Inplace Convert Dataset Views to Concrete Dataset"
source_url: "https://community.palantir.com/t/1180"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "33ddb3b587dbe3eb502a646f7975fd20e85b087f3e3d114171c0b62b389b51d0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Inplace Convert Dataset Views to Concrete Dataset

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-30T04:44:28.834Z updated=2024-08-30T04:44:28.834Z -->

Is there a way to inplace convert dataset view to a concrete dataset, while keeping the original rid of the view (but now it’s a dataset)?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-30T12:58:53.193Z updated=2024-08-30T12:58:53.193Z -->

Chiming in from the Pipeline Builder side-- we don’t support a first class way of turning views into datasets, but I’ll let other folks comment on code repos

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-31T03:01:32.402Z updated=2024-08-31T03:01:32.402Z -->

Hey thanks all for the ideas. I tried to delete job spec from a view and overwrite output in both repo and pipeline builder. both worked ![:+1:](https://emoji.discourse-cdn.com/apple/+1.png?v=12)
