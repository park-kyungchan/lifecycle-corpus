---
title: "DataFrame-based UDFs in Pipeline Builder?"
source_url: "https://community.palantir.com/t/3602"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "00444b38b7d7afc9a27a4b25b6c7d54c49c6786a5dbf2ae18f5f0a7cf0d05aed"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# DataFrame-based UDFs in Pipeline Builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-04-21T12:40:16.460Z updated=2025-04-21T12:40:16.460Z -->

I’m using Python functions as UDFs in Pipeline Builder, via this guide: https://www.palantir.com/docs/foundry/functions/python-functions-builder/

The examples given in those docs are all row-by-row UDFs which take scalar inputs and produce an output per row. Is it possible instead to pass in something like a DataFrame so that I can compute my own aggregation across rows? I believe PySpark calls this a “UDTF”.

I’ve seen cases where an array is stored per row in order to pass an array of values to a UDF to emulate this, but I’m curious whether it’s possible to directly operate across rows in a UDF in Pipeline Builder. Thank you!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-21T14:10:00.432Z updated=2025-04-21T14:10:00.432Z -->

Hi @user. Thanks for your question. This is currently not possible in Pipeline Builder. We only support row-by-row UDFs at the moment.

As a follow up, what are you trying to use a UDTF for?
