---
title: "Best practice to ingesting multiple Excel files added daily to Foundry Compass Folder via Pipeline Builder"
source_url: "https://community.palantir.com/t/1561"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "93a9877ee88f89fee2b8229586573095680a05b53bec975d968b34230bfbf2ab"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Best practice to ingesting multiple Excel files added daily to Foundry Compass Folder via Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-16T21:24:49.354Z updated=2024-10-16T21:26:18.844Z -->

Hi: We have old-school set of excel files that are being submitted and made available in a Compass Folder.

Note:

- Each Excel file may have multiple tabs with different schemas

- Plan is to eventually transform the data into single ontology dataset

What’s the best practice way of ingesting these growing number of excel files using Pipeline Builder?

cc: @user

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-16T21:32:42.480Z updated=2024-10-16T21:32:42.480Z -->

If all excel files are in the same dataset then it’s possible to use the Parse Excel board to create a structured dataset. If they all have different schemas then this becomes somewhat more difficult but you could use the board multiple times with different schemas and filter / coalesce the outputs.

If each excel file is it’s own dataset then this can’t be done in pipeline builder today but people have used Logic Flows https://www.palantir.com/docs/foundry/building-pipelines/logic-flows-overview/ to do this kind of thing in the past.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-16T22:51:09.584Z updated=2024-10-16T22:51:09.584Z -->

> If they all have different schemas then this becomes somewhat more difficult but you could use the board multiple times with different schemas and filter / coalesce the outputs.

The situation of Excels with different schemas is actually quite straightforward to handle now.  As long as the tables in the various Excel sheets have headers and those headers are consistently on the same line, you can just use the “Treat first row (after skipping) as header” option and you will get a “wide union” that respects which fields are present in which sheets (and in what order).
