---
title: "Make regex non-case sensitive"
source_url: "https://community.palantir.com/t/1501"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "e711dec599dd266c6e93ab1d053ba4eb83e8419d94741d300adcfa79672c4760"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# Make regex non-case sensitive

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-09T14:18:11.627Z updated=2024-10-09T14:18:11.627Z -->

I’m writing this regex in Pipeline Builder:

`(dba|o/a|d\.b\.a\.|oa|dba:)`

It should to replace any of these strings with empty strings:

dba

o/a

d.b.a.

oa

dba:

I want to make it non-case-sensitive - have tried a few variations like this:

`(dba|o\/a|d\.b\.a\.|oa|dba:)/i` (suggested by ChatGPT)

and this:

`(?i)(dba|o/a|d\.b\.a\.|oa|dba:)`  (suggested by AIP Assist)

neither seem to work - anyone know how to do this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-09T15:50:56.147Z updated=2024-10-09T15:51:48.459Z -->

The ?i should make it non case sensitive. Do you have an example input where this doesn’t work and what you’re getting instead? I pasted in the regex suggested by AIP Assist and it looked like it worked

[![Screenshot 2024-10-09 at 11.51.31 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/4cca0b2357ea76967a394f315fd8cafdddcd9a02_2_690x331.png)Screenshot 2024-10-09 at 11.51.31 AM1218×586 41.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/4cca0b2357ea76967a394f315fd8cafdddcd9a02.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-09T16:11:04.832Z updated=2024-10-09T16:11:04.832Z -->

The problem here may actually that Pipeline Builder doesn’t respond to certain inputs in the way I’d expect.

I tried the AIP-assist suggested pattern, and it returned the previous query -which was without (?i)

So perhaps it’s a problem to do with something like caching queries - even though I refreshed the page + went in and out of my pipeline.

FWIW I’ve seen behaviour like this before with regexes - you update the regex, and the output doesn’t change.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-10-10T13:13:38.148Z updated=2024-10-10T13:13:38.148Z -->

Are you always clicking “Apply” after making your change? I wasn’t able to reproduce that behavior in my pipeline but if you have a repro please share!

It sounds like the regex works but let us know if you have further questions
