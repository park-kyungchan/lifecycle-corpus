---
title: "How can I download an Excel file stored in a Dataset from a Workshop application?"
source_url: "https://community.palantir.com/t/621"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5be32189ea8d8505267b1b22cb1910ecea3d4855c4646008138f3d2f07c20107"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I download an Excel file stored in a Dataset from a Workshop application?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-03T10:28:00.463Z updated=2024-07-04T11:01:18.478Z -->

I’m generating reports in Excel files, that are very large. I need to process millions of rows to generate those Excels, so I need to perform this in a pipeline.

Given I generate one Excel per day, I use an incremental transform.

Once generated, how can I let my users in Workshop to download those files on click of a button or equivalent ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-03T14:28:03.915Z updated=2024-07-03T14:40:11.245Z -->

I think you could create an additional dataset which contains the list of file names that you have generated, and index these names in a “File” Object Type.

Then in workshop, you would have a [loop layout](https://www.palantir.com/docs/foundry/workshop/loop-layouts/), looping over this list of File objects. And the looped module would contain a simple [button with a URL variable](https://www.palantir.com/docs/foundry/workshop/widgets-button-group/#url)  (and any other widgets to display eventual metadata that your File object contains). And the URL would be for instance:

`https://FOUNDRY_STACK/foundry-data-proxy/api/web/dataproxy/datasets/ri.foundry.main.dataset.1b62272f-a231-4acb-90bf-3857c043336a/views/master/<MY_FILE_NAME>.xlsx`

And the button would thus trigger the download of your xlsx file.

(This endpoint is not documented and might therefore be subject to change)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-03T14:33:29.691Z updated=2024-07-03T14:33:29.691Z -->

Instead of a loop layout, you could also maybe use a parametrised URL column in an object table
