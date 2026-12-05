---
title: "Getting \"No allowed parameters defined\" error when there are parameters defined"
source_url: "https://community.palantir.com/t/1410"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "78c635855c2464d7f4d88df377f9f870f8b723ba1ff6e2d29d962545a51d95b6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Getting "No allowed parameters defined" error when there are parameters defined

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-01T13:17:36.647Z updated=2024-10-01T13:17:36.647Z -->

Hello. Setting default values for a form linked to a “modify object” action usually works fine. Today, it’s telling me no parameters are configured when they are, in fact, configured. See screenshots attached. It says “No allowed parameters” but there are allowed parameters. I’ve set up this type of actions many times before so very keen for help to figure out what’s different this time. Thanks.

[![Screenshot 2024-10-01 at 12.21.34](https://canada1.discourse-cdn.com/palantir/optimized/2X/0/0155d403c3149f50e023b991f7276abe12e9371f_2_690x342.png)Screenshot 2024-10-01 at 12.21.342858×1418 334 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/0155d403c3149f50e023b991f7276abe12e9371f.png)

[![Screenshot 2024-10-01 at 12.21.57](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/558adbe7b972fd530547e75a193a0138e61d7dc2_2_690x342.png)Screenshot 2024-10-01 at 12.21.572860×1418 343 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/558adbe7b972fd530547e75a193a0138e61d7dc2.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-01T14:41:40.431Z updated=2024-10-01T14:46:01.603Z -->

Hi,

It seems that the `UserAccessMachineObject` is now set to “Allow multiple values” (I noticed this in the function code). The `Parent Org Id` parameter might be expecting a single object reference by default. This setup works when `UserAccessMachineObject` is a single object, but now that it has become an array, it doesn’t qualify as valid input because it’s no longer clear to the action which one object should be used to retrieve the default value from.

Is there a specific object from the multiple `UserAccessMachineObject` entries that you would like to use to set the default value? You could perhaps pass that in separately as a single object parameter

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-01T15:10:11.333Z updated=2024-10-01T15:10:11.333Z -->

Hello, yes it seems this is the problem: the “set default value” only works if you *disable* the “allow multiple values” option.

In other words, you cannot pull the current values of multiple objects to use an action to edit those or different properties in bulk.

So my feature or solution request would be:

1. Minimum: Better error message for that one as I think specifying “multi-selection not compatible with default values” would be more clear

2. Ideal: Ability to *natively* have default values with multi-selection enabled (I say natively because I learnt you could technically do this in a workshop with a typescript function today).

Thanks for your quick response!
