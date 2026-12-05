---
title: "Save vs Deploy in Pipeline Builder (how to commit logic changes)"
source_url: "https://community.palantir.com/t/1884"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c641babc126ac918adca7f59f7e3c41a57405a84fc36d58f9970b574cc5d0be1"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Save vs Deploy in Pipeline Builder (how to commit logic changes)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-15T09:39:23.828Z updated=2024-11-15T09:39:23.828Z -->

In PB we’re noticing behaviour that if the logic in a pipeline isn’t first applied by building from the pipeline then the pipeline won’t run with the new logic when triggered from outside the PB UI, e.g. in data lineage or through schedules. It seems the “deploy” button in PB acts like a commit of the new logic and until this is done the previous logic is used, with the save button acting more like a saved state of the work. Is this a correct assumption?

Would it be possible to have a commit button. In some cases we don’t want to immediately build the pipeline but do want to commit the changes so that the next time the schedule runs it uses the new logic.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-15T10:01:53.082Z updated=2024-11-15T10:01:53.082Z -->

Hi!

The save button indeed only saves the code, when deploy deploys it to the pipeline running (so it gets picked up by any schedule running those datasets).

So save ~= commit, deploy ~= deploy to the branch’s prod.

I would recommend to use branches if you do not want to immediately build the pipeline but want to be able to test and build without impacting what’s running on your main branch (and protect it if you want others using it to respect that practice).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-15T10:07:22.442Z updated=2024-11-15T10:07:22.442Z -->

You can also Deploy without building using this configuration in the deploy panel.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/3/3671a30685fd2ac7a248e536cdfb77b51922869c.png)image708×470 24.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3671a30685fd2ac7a248e536cdfb77b51922869c.png)

Note, this is not available for Object Targets, they must be built to be deployed.
