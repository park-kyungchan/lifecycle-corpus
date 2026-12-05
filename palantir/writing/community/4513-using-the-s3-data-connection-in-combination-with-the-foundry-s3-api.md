---
title: "Using the S3 Data Connection in combination with the Foundry S3 API"
source_url: "https://community.palantir.com/t/4513"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-07-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "08ff1b1ed6798901f9ba2ef230e0b50dcf0809354dc4551b99f4c1e4635738e2"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 9 regular posts); usernames omitted."
---
# Using the S3 Data Connection in combination with the Foundry S3 API

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-07-16T21:46:51.511Z updated=2025-07-16T21:46:51.511Z -->

Does anyone have experience using the combination of:

- the S3 sync data connection type

- the Foundry S3 API (https://www.palantir.com/docs/foundry/data-integration/foundry-s3-api), being used to do a Foundry-to-Foundry file sync there, on a file-based dataset

I’m trying to figure out what is misconfigured in my setup. I’m getting a CUSTOM_CLIENT exception when trying to finish setup of the connector and preview the S3 bucket (which is the Foundry dataset on another stack). However, I know that the credentials are set up correctly–when I try importing that data connection into a code repo and test it with Boto3, getting temporary credentials based on the configured secrets, it all works correctly. I think the endpoint and url formatting may be off, but after many permutations and switches and tweaks, I’m still getting the same error.

I can’t use the magritte-foundry sync type in this case as an alternative. I’m trying to do this with a file-based dataset, sync it incrementally, filter by prefix, and limit the number of files per transaction. Those kinds of options aren’t in the magritte-foundry sync, since it seems to be built more for tabular datasets.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-07-17T18:41:52.558Z updated=2025-07-17T18:41:52.558Z -->

Thanks for the prompt reply!

[![foundry_s3_api_data_connection_example](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/447b5e07498dd136642685bd4d048a600b20e9d5_2_690x395.png)foundry_s3_api_data_connection_example743×426 51.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/447b5e07498dd136642685bd4d048a600b20e9d5.png)

Here is a redacted version. The CUSTOM_CLIENT exception I’m getting is “Host not found. Please check that you have added the correct egress policies to the source.” But I do have the DNS added for this host as an egress policy, and I also know that importing this source and accessing that same endpoint and bucket via boto3 connects fine.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-07-17T19:06:06.855Z updated=2025-07-17T19:06:06.855Z -->

Oh yeah I forgot to mention, I did try that after your suggestion. Same error though.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2025-07-17T19:32:19.549Z updated=2025-07-17T19:32:19.549Z -->

What do you mean by that? Oh by the way, I should note, I’m trying to connect to *another* stack–that foundry host url is for the other one. But it is on the egress/ingress lists–we’ve got other data connections and syncs between the stacks, in this direction. Additionally, as I mentioned, in Boto3, with those same paths defined for connection and the same set of credentials, the bucket contents are accessible and match to expectations.

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2025-07-17T20:04:19.948Z updated=2025-07-17T20:04:19.948Z -->

That worked! Thank you so much!
