---
title: "How to view all dependencies of a Java Transform?"
source_url: "https://community.palantir.com/t/2119"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e5b154edaf15e399b1dc4141a7dafb599d71c7607c774418bf81deee0eefc3f5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# How to view all dependencies of a Java Transform?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-06T16:02:04.029Z updated=2024-12-06T16:02:04.029Z -->

I would like to check all the packages my Java Transform depends on, and possibly pin the packages’ versions. I know I can pin versions in build.gradle for explicitly imported packages. What about ones that come with default setup? How could I view all dependencies?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-09T22:19:11.383Z updated=2024-12-09T22:20:13.165Z -->

You are able to see the external dependencies of your java transform by looking at the `dependencies` tab from spark details. This is accessible from the finished job page → spark details → dependencies.

Unfortunately the internal dependencies will not be shown here. you can however see some of the details, like spark version or java module version, in the `environment` tab of spark details

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-10T03:44:57.157Z updated=2024-12-10T03:44:57.157Z -->

Thank you!

Can I safely assume internal dependencies stay the same unless the version of Transforms has been changed?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-10T10:06:20.800Z updated=2024-12-10T10:07:39.992Z -->

If the user code does not introduce any new dependencies (i.e. manual or with repository upgrades) and the `sparkModuleVersion` outlined in the `Environment` tab stays the same, it is safe to assume there will no dependency change.

Always check the `sparkModuleVersion` though, as automatic upgrades of such version can come through and bring new dependencies.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-10T17:03:37.355Z updated=2024-12-10T17:03:37.355Z -->

You can find more information about transforms versioning system in public documentation https://www.palantir.com/docs/foundry/transforms-common/transforms-versions
