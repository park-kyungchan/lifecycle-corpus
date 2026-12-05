---
title: "Can I edit (writeback, via Action) Objects that are backed by a stream?"
source_url: "https://community.palantir.com/t/1675"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f134b783f3420f8cad3d2f2e4340bf4c292d07f746ea4b8399f1d8306b66f042"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I edit (writeback, via Action) Objects that are backed by a stream?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-29T12:01:45.457Z updated=2024-10-29T12:01:45.457Z -->

I have a stream that backs an Object Type.

I would like to perform edits on this Object Type, via action, for example to change the value of a property.

Are edits supported for stream-backed Object Types ? Are there any alternatives ?

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2024-10-29T21:14:12.656Z updated=2024-10-29T21:15:35.161Z -->

Streaming edits are not supported ([docs](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/#current-product-limitations-of-streaming-object-types))

There are a few workarounds:

1. Hit the actions api using an async UDF (or python function) to create a batch object

2. Write a message to a stream using stream proxy that gets union to the stream backing the dataset. Pass the edits through this stream
