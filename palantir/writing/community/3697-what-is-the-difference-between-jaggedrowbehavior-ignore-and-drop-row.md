---
title: "What is the difference between jaggedRowBehavior \"Ignore\" and \"DROP_ROW\"?"
source_url: "https://community.palantir.com/t/3697"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-28"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3286218f3d4b205f18802d6518d3ba9649595038239437f5f37752789683113d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# What is the difference between jaggedRowBehavior "Ignore" and "DROP_ROW"?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-28T14:04:50.161Z updated=2025-04-28T14:04:50.161Z -->

I can see the option to drop jagged rows in the Edit Schema section, but I can also directly edit the schema to “IGNORE”. Is there a difference between these two behaviors? Does IGNORE replace missing columns with null, whereas dropping would remove the row entirely?

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/6/64fe10aa16d26ba411d03c9641b433482acfd1a9.png)image300×456 13.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/64fe10aa16d26ba411d03c9641b433482acfd1a9.png)

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/f/fbe08a05ea3d85b84b3e03fb8650bddf1a03a47c.png)image766×210 7.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/fbe08a05ea3d85b84b3e03fb8650bddf1a03a47c.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-28T19:48:50.747Z updated=2025-04-28T19:53:36.544Z -->

Hey are you seeing this in the Pipeline Builder app?

1. **Ignore**:

- When `jaggedRowBehavior` is set to “Ignore”, the system processes the jagged rows as they are… typically I would either put REPLACE_WITH_NULL or Drop instead of Ignore

1. **Drop**:

- This will discard any rows that do not match the expected number of columns. This ensures that only complete rows are processed and passed through the pipeline, maintaining data consistency and integrity. Rows with missing columns are not included in the output, effectively filtering out incomplete data.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-04-28T20:25:00.648Z updated=2025-04-28T20:25:00.648Z -->

Ah sorry, I saw this issue due to some PB transforms erroring out, but this definitely more of a general dataset thing than a PB thing.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-04-29T00:39:46.746Z updated=2025-04-29T00:39:46.746Z -->

Also looks like REPLACE_WITH_NULL is in invalid value for this field. I see the options are DROP_ROW, THROW_EXCEPTION, IGNORE. I was imagining IGNORE as REPLACE_WITH_NULL effectively, but are you saying that with IGNORE, the system would process jagged rows by “mixing” rows together?

Thanks for your help!
