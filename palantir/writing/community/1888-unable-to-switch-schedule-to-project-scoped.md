---
title: "Unable to switch schedule to Project scoped"
source_url: "https://community.palantir.com/t/1888"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "46e1a56e00de5b3ce8742690caf9906e45bd31937e08645d1e8a57cc6e85cadd"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Unable to switch schedule to Project scoped

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-15T13:20:46.713Z updated=2024-11-15T13:20:46.713Z -->

I have a schedule whose build scope is User that I would like to switch to Project Scoped but I am unable to and the platform doesn’t give me a clear indication as to why. Some details about the pipeline:

- Consists of three datasets, all Python transforms

- All part of the same project (though eventually i’d like to understand if I can do project scoped schedules for datasets across multiple projects)

- I have access to all the datasets

- No special circumstances apply to this pipeline as far as I can tell (sever permissions, markings, external transform or API calls, etc.)

Here’s what I see in the schedules sidebar in Data lineage when I edit the schedule.

[![Screenshot 2024-11-15 at 8.19.11 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/519cec0ac7f19b7ebbe64c6f954827ab94f7d933_2_690x249.png)Screenshot 2024-11-15 at 8.19.11 AM1440×520 49.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/519cec0ac7f19b7ebbe64c6f954827ab94f7d933.png)

Any suggestions or explanations for why Project scoped schedules isn’t an option here?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-15T14:40:24.604Z updated=2024-11-15T14:40:24.604Z -->

There are two reasons I can think of:

- (1) The user doesn’t have necessary permissions to create a schedule in the project of one of the targets (the default permission set requires user to have edit permissions on the projects).

- (2) One of the target dataset’s job spec is in `"USER_TOKEN"` mode (if all of the targets are regular code repo transforms, then this can happen when the code repo is configured to run in “insecure mode” through a platform config).

  - You can ccheck this by navigating to the dataset page of the targets, switch to the “Details” tab, go into “Job spec” seciton, and look into the `"tokenMode"` key of the JSON. The value should be `"SCOPED_TOKEN"` for all the targets for the schedule to be in Project scope.
