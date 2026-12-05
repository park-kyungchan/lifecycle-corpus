---
title: "Do UDFs used in pipeline builder inherit the Spark Profiles of the pipeline builder?"
source_url: "https://community.palantir.com/t/203"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5962b4a9eb63688c6072b6ddb6ad87254f20923e7ae7884f67e9a206fd7bd888"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 6 regular posts); usernames omitted."
---
# Do UDFs used in pipeline builder inherit the Spark Profiles of the pipeline builder?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-06T19:46:10.724Z updated=2024-05-06T19:46:10.724Z -->

I noticed a large increase in build times (from ~7 min to >30min) in a pipeline builder after moving some logic to a UDF. Does the UDF inherit the spark profile from the pipeline builder? What else could be causing the increased build times?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-06T20:34:29.560Z updated=2024-05-06T20:34:29.560Z -->

There’s significant overhead to using UDFs in your Builder pipeline as compared to using the built-in functions. An increase from 7 to 30 minutes seems drastic but may currently be expected at scale.

I’d strongly recommend trying to leverage the existing set of functions. We’re continuously growing this set of capabilities and would be interested in identifying the gaps that are forcing you to use a UDF for this.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-07T14:51:35.511Z updated=2024-05-07T14:51:35.511Z -->

It isn’t a gap in functionality but re-usability. There was a request to move logic into a UDF so when it is edited / maintained the changes happen in every pipeline builder that uses it

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-05-07T17:17:42.500Z updated=2024-05-07T17:17:42.500Z -->

Just to clarify given the original question - does the UDF effectively “inherit” the spark profile specified in the PB pipeline? Just sanity checking that these don’t run as a separate process with separate resources.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-05-07T17:26:12.112Z updated=2024-05-07T17:26:12.112Z -->

These UDFs actually do run in a separate process with entirely separate resources. No Spark profiles are being inherited and there’s currently not a way for users to control the resources in that separate environment.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-05-15T16:35:04.102Z updated=2024-05-15T16:35:04.102Z -->

The UDF runs on a sidecar on each executor, so as spark scales the number of executors, each will be given it’s own sidecar to run the UDF. In Batch pipelines, we just released a feature to rune the batch size that is sent to the UDF container when you deploy. This will likely improve performance quite a lot as it minimizes network costs.
