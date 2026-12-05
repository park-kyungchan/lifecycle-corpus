---
title: "What happens if function versions clashes on Marketplace deploy?"
source_url: "https://community.palantir.com/t/4397"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "31226fcb5038886ac07498f4d197d83ee8613718702822a4405367bd7f70acc4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What happens if function versions clashes on Marketplace deploy?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-07-04T16:41:33.926Z updated=2025-07-04T16:41:33.926Z -->

Let’s assume a situation where I have a source project, with some resources, including a function (e.g. initially in 0.1.0)

I package this source, and install it in a project in production mode. The installed function is now (0.1.0)

I then unlock this installation, edit the code repository and tag a new version of this function (e.g. version 1.0.0).

Then in my source project, I also do further edits of the function and also tag a new version of my function. Here, let’s assume I tag the exact same version I manually tag on the installation, so 1.0.0.

I will update my marketplace product with this new version function and install it .. what happens with the version ?

Will the “coming from source” 1.0.0 function clash with the 1.0.0 already on the target installation ? Will it be overwritten ? Will a new function with a different version be installed ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-07-04T16:44:13.565Z updated=2025-07-04T16:44:13.565Z -->

The version will not clash.

On installation, a new version of the target function will be created, and if the function number clashes with a version already present, it will be deconflicted.

In this example:

- The code repository will be overwritten

- The Workshop will have a new version added with what is in the product at this time (and the version of the workshop will be bumped by one, following it’s own “versioning”)

- The Function will have a new version added, at least “equal” to the original version, and potentially above if it has been deconflicted. In this particular case, function 1.1.0 will be created (and not 1.0.0 as it already existed)
