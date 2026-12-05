---
title: "Handling secret rotation of third-party applications"
source_url: "https://community.palantir.com/t/4668"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f664d672be45f1ec6ce62bd7c310fd0981f7d7323e062945c8772d4b8436525b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Handling secret rotation of third-party applications

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-03T19:58:58.456Z updated=2025-08-03T19:58:58.456Z -->

I have a third party application that is powering a backend service that calls Foundry APIs. Security regulations require regular secret rotation. Whenever I rotate the secret of an OAuth application in Foundry, the old secret immediately stops working, causing errors in my backend application until the new secret can be added.

What is the recommended way to gracefully rotate client secrets in third party/oauth applications?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-08-04T13:47:09.242Z updated=2025-08-04T13:47:09.242Z -->

The ungraceful way to do it is to create two OAuth applications, A and B, with identical scopes. Say your app starts off using client A and it’s time to rotate the secret.

1. Rotate client B’s secret. Client B is unused, so this won’t break anything.

2. Switch your app from using client A to client B, with the corresponding new secret.

3. Optionally, wait until client A is fully unused and then rotate its secret. This step is not technically necessary because client A won’t be in use at that point.

Then, when it’s time to rotate again, do the same thing in reverse.

I fully admit that this is an ugly hack. I’ll convert this question to a feature request on our end, since I think it’s reasonable to want something better than this.
