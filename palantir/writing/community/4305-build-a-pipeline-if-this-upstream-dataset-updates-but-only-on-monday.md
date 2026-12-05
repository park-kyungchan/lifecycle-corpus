---
title: "Build a pipeline \"if this upstream dataset updates\" but \"only on monday\""
source_url: "https://community.palantir.com/t/4305"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "386960079af507da04ce6d36df0e54c77aa58a1f3576ec3d83616d72b114f2b6"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Build a pipeline "if this upstream dataset updates" but "only on monday"

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-06-24T10:12:28.981Z updated=2025-06-24T10:23:02.502Z -->

I have 2 pipelines:

- [A] One upstream that updates once per day

- [B] One downstream that needs to update only once per week

I want the downstream one to trigger only after the upstream one built. Otherwise, that would introduce a 24h latency if not worst, in the processing.

So the condition for building [B] becomes “Build B only if we are on monday and [A] built [today]”.

How can I encode that in a schedule ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-24T10:19:42.009Z updated=2025-06-24T10:19:42.009Z -->

Hey @user, in order to achieve this behaviour, you can use an [AND trigger](https://www.palantir.com/docs/foundry/building-pipelines/triggers-reference/#compound-trigger) that combines two or more triggers and only runs when both are satisfied.

Using your specific example above, you could have something similar to the below screenshot setup

[![schedule](https://canada1.discourse-cdn.com/palantir/original/2X/0/010eeeb3556f0c4cd8a3f19545d443820967eb52.png)schedule359×339 15.2 KB](https://canada1.discourse-cdn.com/palantir/original/2X/0/010eeeb3556f0c4cd8a3f19545d443820967eb52.png)

Let me know if that helps!

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-06-24T10:21:56.210Z updated=2025-06-24T10:22:08.246Z -->

I don’t think this will work.

If on Monday, at 12:00PM the upstream pipeline [A] hasn’t yet run “on monday”, then this condition will still trigger.

Given Pipeline [A] builds everyday, the first condition will always be met when the second condition kicks in.

What I’m looking for is rather a “When [A] builds [today] then [run B]”

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-06-24T10:40:35.876Z updated=2025-06-24T10:40:35.876Z -->

I see what you mean now. There can be two ways to configure this:

1. 

On [A], have two schedules, one that builds every Monday (S1) and another that builds all other days of the week (S2).

2. 

On [B] - configure the schedule to run whenever **S1 has run successfully** using an [Event Trigger](https://www.palantir.com/docs/foundry/building-pipelines/triggers-reference#event-trigger).

If you do not want to have two schedules on [A], another option to consider would be:

1. On [A] - leave the schedule as-is.

2. On [B]:

a. Configure the schedule on [B] to run when the schedule on [A] succeeds.

b. Update the logic backing [B] to abort the job when the current day of the week is not Monday.

Let me know if this helps. Unfortunately, with the currently supported triggers, there is no first-class way to specify that [B] should run only on a successful run of [A] on Mondays.
