---
title: "Can I trigger a dataset build from a function in Workshop?"
source_url: "https://community.palantir.com/t/884"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-30"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3847ab8a419245dcf709b92fc6130d8c612574c2c3259eecf728d4d18923bfb0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 17 regular posts); usernames omitted."
---
# Can I trigger a dataset build from a function in Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-30T21:20:14.471Z updated=2024-07-30T21:20:14.471Z -->

I have a Python transform that I want to trigger by pressing a button in a Workshop.

The *hacky* solution would be to create a small object, materialize that to a dataset, and trigger the build on that dataset changing … but is there a cleaner solution?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-31T08:31:24.800Z updated=2024-07-31T08:31:24.800Z -->

Calling a [Webhook from an Action](https://www.palantir.com/docs/foundry/action-types/webhooks/), where the “external system” is Foundry’s API for building datasets, is in principle the right approach here. However, since endpoints for building datasets are not currently exposed via the [public API](https://www.palantir.com/docs/foundry/api/), you would have to use private API endpoints, and this would potentially increase the long-term maintenance burden. Considering that, I would personally use the “hacky” approach that you selected if I were in your position (though it’s worth noting that creating an object and waiting for the materialization to update would be a higher-latency implementation than triggering a build directly, so that’s another aspect to consider).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-31T08:37:13.793Z updated=2024-07-31T08:37:13.793Z -->

Another *hacky* solution could be embedding a hidden Slate App: toggle a workshop variable to a certain value and back on button click, and pass this variable to Slate. And in Slate, on this variable being a certain value, trigger a query to the desired API endpoint.

Or embed a Slate button.

There is however the same maintenance issue that @user pointed out.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-08-06T16:44:09.471Z updated=2024-08-06T16:44:09.471Z -->

Just wanted to flag that we are working on exposing an endpoint to trigger builds via the public API that will be available within the next few months. I’ll follow up here once this endpoint is available in beta.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-08-22T17:25:33.956Z updated=2024-08-22T17:25:33.956Z -->

It should be available within the next few weeks. When it becomes available, you should see it appear on https://www.palantir.com/docs/foundry/api/ under a new “Builds [V2]” section.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2024-09-24T14:22:20.665Z updated=2024-09-24T14:22:20.665Z -->

The API is now available and will be in the public API docs soon. You can also find some docs for this API in the [Python SDK repo](https://github.com/palantir/foundry-platform-python).
