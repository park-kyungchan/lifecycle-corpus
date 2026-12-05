---
title: "How do parallel Object Edit/Reads resolve?"
source_url: "https://community.palantir.com/t/2222"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-16"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "0a37cdb868bcf41607756af00b7cfd42a004d63b306798a656d2ce909512ef9c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# How do parallel Object Edit/Reads resolve?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-12-16T10:30:42.382Z updated=2024-12-16T10:31:04.635Z -->

I have an Object-Type called “Research Chunk”, which is linked to a parent Object-Type called “Research Report”. A Report may have many Chunks. Very similar to the “semantic chunking” AIP Example.

I’ve written a Logic function to do some work on a single Chunk, and I run this on all the Chunks for a Report through Automate. When every Chunk has reached a “Processed” state, I’d like to change the parent Report to also have a “Processed” state.

I’d like to have this as a step at the end of the Chunk-processing Logic: Set this Chunk to “Processed”, and if all other Chunks for this Report are too, then also flip the Report to “Processed”.

What will happen if I set the Automate to run with Parellelism? Could there be a race condition where two Chunks both finish near enough to each other that they think the other is still “NEW” and therefore neither flips the Report’s status? Or does the Ontology implement some kind of Read/Write lock so that one of the Chunks will wait for the other’s Edit to be registered?
