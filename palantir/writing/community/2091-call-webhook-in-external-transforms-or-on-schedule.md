---
title: "Call webhook in External Transforms or on schedule?"
source_url: "https://community.palantir.com/t/2091"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-12-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bf37f33ad92140939a6d27dd305eba0835b8b1060a94fdaa2302a61246d3ba34"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 4 regular posts); usernames omitted."
---
# Call webhook in External Transforms or on schedule?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-12-04T11:54:01.861Z updated=2024-12-04T11:54:01.861Z -->

I did setup a webhook to a particular API endpoint to fetch some data. The webhook is only pulling data.

Now I want to automate this, to run every 5 minutes to pull this data and save it in a dataset.

What is the most straighforward way to do so ?

Can I just call this webhook in an external transforms so I don’t have to code again the API calls in python ?

Can I just schedule the webhook somehow ?

The intent is to store this data to have an history of what a particular endpoint is exposing, hence objects are not necessary for it.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-04T14:30:37.688Z updated=2024-12-04T14:30:37.688Z -->

To achieve this you could wrap the webhook in a typescript function, create an action that calls that function, and then use Automate to schedule that action. In that function, you can create result objects for the results of each webhook execution.

Alternatively like you mentioned you could use external transforms. Unfortunately there’s no first class way to call webhooks from external transforms. One workaround would be to:

1. Create an action that calls the webhook

2. Create an OSDK

3. Create a REST API source for your own Foundry with your OSDK credentials

4. Use that source in your external transform

But that’s fairly convoluted and adds a fair bit of overhead to each call, so I would recommend just rewriting the calls for the transform (or going with the first option).

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-06T00:33:47.395Z updated=2024-12-06T00:33:47.395Z -->

We’ve additionally recently published (beta) streaming apis that should ease these workflows, if you’re interested in going the streaming route: https://www.palantir.com/docs/foundry/api/streams-v2-resources/streams/publish-record-to-stream/
