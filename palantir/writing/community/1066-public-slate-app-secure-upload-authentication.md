---
title: "Public Slate App secure-upload authentication"
source_url: "https://community.palantir.com/t/1066"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0494cfb95543462a54de15af1be2947ea6ca74a1dbb971725195e4c6d8fe6d00"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Public Slate App secure-upload authentication

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-19T14:03:41.001Z updated=2024-08-19T14:03:41.001Z -->

Hi, can you help me understand how secure-upload works? We’ve added the datasource and enabled the endpoints via the slate admin panel. I followed the public docs, but got lost on the last step (step #4) – the docs explain secure-upload-raw via https, but secure-upload has a wizard for assembling the query via service api. How do I pass the query the token that we generated in the previous steps?

Docs: [ Upload data for public applications](https://www.palantir.com/docs/foundry/slate/public-applications-data-upload/)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/58d805a9d4ac198df9e93e33281f94c98cc16d46_2_327x500.png)image784×1196 63.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/58d805a9d4ac198df9e93e33281f94c98cc16d46.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-21T16:51:52.231Z updated=2024-08-21T16:51:52.231Z -->

It seems you may be using the `secure-upload` datasource, as opposed to the `secure-upload-raw` datasource (See the first point in [Create query for data upload](https://www.palantir.com/docs/foundry/slate/public-applications-data-upload/#4-create-query-for-data-upload)). The former datasource has a set of fields, but the latter allows you to directly edit the JSON request body. That should allow you to set up your secure upload.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-21T17:51:09.892Z updated=2024-08-21T17:51:09.892Z -->

Is there a way to use `secure-upload` to upload a file to a dataset or is this only possible via the blob service with `secure-upload-raw`?
