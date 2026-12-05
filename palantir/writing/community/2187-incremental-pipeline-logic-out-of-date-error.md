---
title: "Incremental pipeline \"logic out of date\" error"
source_url: "https://community.palantir.com/t/2187"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6597193a5a247055ad077e1231da45c6d328fbde4418f10dd34e68f1b4116e88"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (8 of 8 regular posts); usernames omitted."
---
# Incremental pipeline "logic out of date" error

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-11T22:42:46.688Z updated=2024-12-11T22:42:46.688Z -->

I’m trying to add a column to an incremental dataset. Right now, the dataset is configured to append only new rows. When I add the new column (called *state_workflow*) and deploy the pipeline, I get a warning that the logic is out of date and the *state_workflow* column is all null. I’ve tried redeploying it but to no success. Any chances someone has ran into this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-11T22:48:39.981Z updated=2024-12-11T22:48:39.981Z -->

Hi @user are you trying to snapshot this so that the state_workflow column is populated? If it’s incremental I would expect that when you add a new column only the new rows will have that column populated unless you snapshot.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-11T22:51:38.329Z updated=2024-12-11T22:51:38.329Z -->

Hey @user, what does it mean to snapshot? But yes, I’n trying to get all the current rows to be populated with the new *state_workflow* column (as well as any new rows!).

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-11T23:00:54.925Z updated=2024-12-11T23:00:54.925Z -->

@user I realized I’ve been using the wrong terminology, the input dataset in the pipeline is a snapshot, but the output dataset—the one I’ve configured to append only new rows—is the one that keeps giving me the error that the logic is out of date (despite redeploying).

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-12-11T23:04:03.531Z updated=2024-12-11T23:04:22.862Z -->

oh I see so if you change the write mode to be snapshot you’ll lose the historic data? because the input dataset only has the latest X rows

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-12-12T15:09:25.867Z updated=2024-12-12T15:09:25.867Z -->

With the way we have it currently set up, the (snapshot) input dataset gets update once a day. Some of the rows may change, some of them stay the same. In a transform, we concat the unique ID of each row with current date and make that the new ID for each row. The output dataset uses this new concat ID as the PK for the *append only new rows* write mode.

I want to add the *state_workflow* column into the output dataset for all existing rows, as well as all new rows. I’m realizing now that I don’t think I can modify previously created rows. Though I just checked today and it looks like new rows that were added today to the output dataset are now non-null.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-12-16T14:26:05.420Z updated=2024-12-16T14:26:05.420Z -->

Sorry for the delay here but yes that’s expected behavior that only the new rows will get this new field populated. Is this field calculated by doing some computation on already existing rows or is it a new column that is now being brought in from the backing dataset?

If you still want to backfill your older rows with this value and the answer to the above is the former, a workaround we’ve seen is people snapshot/save the historic dataset, calculate the values, and then union that dataset with the new rows you get from the incremental pipeline

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-12-16T16:25:17.072Z updated=2024-12-16T16:25:17.072Z -->

Ah great, thanks very much! That makes a lot of sense, I’ll try that:)
