---
title: "Perform 100k API calls at scale, from dynamic user selection"
source_url: "https://community.palantir.com/t/2839"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8b1ca352c2471b2746d9608561ec0902c194a7a56cae9b59f50f2514e7c57c27"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Perform 100k API calls at scale, from dynamic user selection

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-02-10T14:13:18.162Z updated=2025-02-10T14:16:51.045Z -->

I want to let my users select a bunch of objects (100k-10M) from a Workshop application and for each of those object, one API call shall be executed.

The API call is very small and quick, and the response might need to be written back to the same object or another one.

What is the simplest way to achieve this workflow in Foundry ?

*Note: The workflow is particular challenging because of the “dynamic” nature of the selection.*

The simplest and most robust I can see is to use [this community post to select objects](https://community.palantir.com/t/how-to-record-a-very-large-selection-of-objects-from-a-user-for-pipeline-processing/2783) and then use writebacks/materializations in addition of External Transform, so that each row representing an object is processed as part of a transform.

This has some downsides (a bit complex for a new dev to set this up, as this touches a few parts of the platform; need to handle the incrementally, need to make the external transform resilient to failures, etc … ) hence maybe there is another approach that would be simpler.

e.g. How would doing this in Automate would work ? Would that be efficient ? In how much time can we expect the API calls to be performed ?

Bonus point: If this is possible to set “when” should the API call be sent (e.g. at 1h granularity).

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-10T19:53:35.063Z updated=2025-02-10T19:53:35.063Z -->

Haven’t done this before, but I think you could leverage automate as follows:

1. add an edit-only property called execute to the object

2. have an action that can set this property to true

3. in workshop, allow the user to select any arbitrary number of objects and run the action on it

4. Create an automate that evaluates the object set (every x amount of time)

5. When that automate is triggered - run a function backed action to hit the api and write it back to the object.

Unknowns:

- If your api has a batch endpoint, you could hopefully call this in batch. I am not sure how to configure an automate to call the action one time per batch.

- API Call times - I think this would depend on rate limiting, number of batches, and evaluation criteria (i.e. run every time the objects get changes, every x amount of time etc)
