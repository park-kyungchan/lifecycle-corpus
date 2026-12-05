---
title: "Viewing/debugging deployed function definition for a function-backed action"
source_url: "https://community.palantir.com/t/415"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2077017e448c000e447691e5245336ebce7e8b07e63cd4811a799f5a57789efb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Viewing/debugging deployed function definition for a function-backed action

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-11T15:48:41.786Z updated=2024-06-11T15:48:41.786Z -->

I’m using Marketplace to deploy a function-backed action, and would love to debug some inconsistency that I’m seeing in behavior between the source action and the deployed action.

How can I view the exact definition of the deployed function that’s being used to back the action? Right now I see a ‘Repository Not Found’ error in OMA but the action/function can be triggered, implying that it does exist *somewhere*.

[![Screenshot 2024-06-11 at 11.46.58 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/aa56409930df397cb42d7c29e55f22ad9173e7f7_2_690x204.png)Screenshot 2024-06-11 at 11.46.58 AM1684×500 23.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/aa56409930df397cb42d7c29e55f22ad9173e7f7.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-11T18:03:10.809Z updated=2024-06-11T18:03:10.809Z -->

This is not possible at the moment.

When Functions are deployed via Marketplace the repository is not installed. Instead, only the transpiled JavaScript that is created at publication-time is installed. This transpiled JavaScript is what allows you to execute the Function.
