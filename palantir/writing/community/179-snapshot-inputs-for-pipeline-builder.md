---
title: "Snapshot Inputs for Pipeline Builder"
source_url: "https://community.palantir.com/t/179"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-01"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "741327002faf8a7ec913c117b5d344d0e902a40ffa0cb999c8ee1ca6d9b0f999"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Snapshot Inputs for Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-01T17:46:01.280Z updated=2024-05-01T17:46:01.280Z -->

I have an incremental pipeline builder pipeline where I would like some inputs to be updated via snapshots without breaking the “incrementality” of the pipeline. I believe you can do this in code repositories via the snapshot_inputs parameter of the incremental decorator.

Is there a way to achieve the same functionality in pipeline builder?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-01T18:09:12.493Z updated=2024-05-03T13:34:26.423Z -->

You can specify whether you want your input to be Snapshot/Incremental by using the dropdown that appears when you select an input dataset

![Screenshot 2024-05-01 at 2.08.43 PM](https://canada1.discourse-cdn.com/palantir/original/1X/b9b44dcd6125a8799f59f288a54de912b8801a95.png)

You should be able to have both snapshot and incremental inputs, however, for the incremental dataset make sure all the requirements listed [here](https://www.palantir.com/docs/foundry/building-pipelines/create-incremental-pipeline-pb/#part-2-validate-incremental-requirements) are met (otherwise it will treat it as a snapshot). In addition, if any snapshot input updates (as a snapshot) then the entire pipeline builder pipeline will also snapshot even if there are incremental inputs.
