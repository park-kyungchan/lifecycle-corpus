---
title: "Transforms on several materialised datasets"
source_url: "https://community.palantir.com/t/7412"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-10-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "deebe2306b33e67cea86eb973a5d3bc83502b127b4d0a82f1d933f69925c751d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 7 regular posts); usernames omitted."
---
# Transforms on several materialised datasets

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-10-27T11:17:34.952Z updated=2026-10-27T11:17:34.952Z -->

i’ve currently got a calculation job object that materialises and kicks off a transform. The transform depends on other materialized datasets which may or may not be built-in time when the transform is called… how can i get around this ‘race condition’ problem?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2026-11-02T15:42:40.595Z updated=2026-11-02T15:42:40.595Z -->

Hey @user ,

So, for context this is a Financial ‘Calculator’ that performs many different calculations/formulas with various different inputs, that gets updated at different times.

Therefore, wrapping into AND conditions would not be feasible.

What I ended up architecting was a “Job Request” object that has a function-backed Action which is responsible for resolving the relevant inputs for a formula and then using the Ontology API to get the last updated timestamp, and putting in one of the object’s property.

Then, inside of my transform, I check the relevant materialised datasets of my inputs against my dataset registry and checks that the last updated time was greater than or equal to the last update time marked on my Job Request object.

This seems to have done the trick for me.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2026-11-03T03:21:45.045Z updated=2026-11-03T03:21:45.045Z -->

Hey @user

The # of calculation output(s) was greater than 10k (c. 3m+) and so doing this at the Ontology layer was going to be difficult.

And, thanks for your help on this @user , I agree there’s the need for this to fail loudly. We have a sequential dataset that runs after the main calculation results are computed, which certifies whether the job request has failed or succeeded.
