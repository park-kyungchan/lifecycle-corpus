---
title: "Materialize an Object Type to a Dataset if backed by a Restricted View?"
source_url: "https://community.palantir.com/t/1507"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c4b898a70e539a10156a98b04a754800fa0812565616b15b3a72e09672b5b2e3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Materialize an Object Type to a Dataset if backed by a Restricted View?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-10-10T15:41:49.378Z updated=2024-10-10T15:41:49.378Z -->

I have an object backed by a restricted view. I want to materialize the Object Types into a dataset, that will be locked down.

I get the following error:

`Cannot export as dataset; gps policy enforcement is required`

Can I do this ? How can I do this ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-14T21:56:12.630Z updated=2024-10-14T21:56:12.630Z -->

This error is likely thrown because your restricted view includes columns that are represented in the ontology as strings or arrays of strings. In order to materialize the object type as a dataset, those columns need to be represented in the ontology as Marking properties, where you can then specify either the maximum CBAC marking or the set of allowed mandatory markings.

We have updated the error string, in an upcoming release it will read:

`Cannot export as dataset; gps policy is not compatible. Marking filters within the restricted view policy must be ontologized as marking properties, not string properties, so that a max CBAC classification or mandatory marking set can be configured.`
