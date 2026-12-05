---
title: "How can I import proprietary Java library in a Java code repository for transforms?"
source_url: "https://community.palantir.com/t/4629"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c85301bfc83a7a71f48cb3227f75e4ab1e424d43c2c6462dff357a3eeb676e3f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# How can I import proprietary Java library in a Java code repository for transforms?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-30T07:14:26.006Z updated=2025-07-30T07:14:26.006Z -->

Similar to [this post](https://community.palantir.com/t/how-do-i-add-a-java-library-to-java-transforms/565), but for proprietary library.

If I want to import a java library that is not available in the normal repository, that is for example proprietary or custom, what should be the steps to follow ?

Create an artifact repository in Foundry, upload the library and reference it in Java transforms ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-07-30T07:54:09.805Z updated=2025-07-30T07:54:09.805Z -->

Hey!

Yes, uploading to an artifacts repository and using that as backing repository to your regular code repository will allow you to use the jars pushed there.

An alternative is to connect your own Artifactory / custom repository to Foundry (if you have multiple such jars hosted in a repository) which currently is possible by opening a support ticket to Palantir.
