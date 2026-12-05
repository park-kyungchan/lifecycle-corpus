---
title: "How do I determine which resources (specifically datasets) a source has access to?"
source_url: "https://community.palantir.com/t/3792"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9e24636118b8e0d8a9f997ff6bc88d00d70db45674d778e9eb8148884014ba43"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I determine which resources (specifically datasets) a source has access to?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-06T14:20:56.738Z updated=2025-05-06T14:20:56.738Z -->

I am trying to call the ReadTable endpoint from an OAuth client in a code repo, and I’m getting a lot of 403s. It seems like the source may only have perms on datasets in the project/folder it lives in, but I need it to be able to read datasets elsewhere (and I know we have sources that can do this). How does all of this work?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-05-06T15:28:07.432Z updated=2025-05-06T15:28:07.432Z -->

learned that you should treat an oauth user like any other, whose perms are provisioned via group membership / explicit perms on projects/resources
