---
title: "Co-Opting Streaming PBs for Faster Index Times?"
source_url: "https://community.palantir.com/t/2037"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "145681eff116ceb71ad475f2cdab468836b6d33d6c2866000f106ce935c90a38"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Co-Opting Streaming PBs for Faster Index Times?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-27T16:58:16.149Z updated=2024-11-27T16:58:16.149Z -->

Heyo PB team, reaching out with a (potentially hacky) question/ask.

We read in data in ~real-time from client’s SQL DB. Right now, this is an incremental pipeline that results in SNAPSHOT backing datasets which back our objects.

These objects are expected to be as live as possible, and we’re currently working to reduce E2E pipeline latency.

One roadblock that I’ve been thinking about overcoming is long Ontology index times, and I’ve been wondering if there’s a way to leverage streaming-backed objects for this.

On this train of thought, I’ve tried re-implementing our snapshot backing dataset transforms (which live in transforms code right now) in a streaming PB, just to see what the output would look like. The inputs are all in snapshot mode instead of stream.

The resultant dataset is…empty.

Any thoughts here as to why? Is this even something that would work? How else could I “hijack” faster funnel index times with streaming backed objects to get our E2E latency down?

Thankies

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-27T19:12:30.564Z updated=2024-11-27T19:12:30.564Z -->

To understand if you want to use streaming or batch ([streaming vs batch comparison](https://www.palantir.com/docs/foundry/building-pipelines/stream-vs-batch/#comparison-streaming-vs-batch)), I’d think you would need to think about what is your e2e pipeline latency goal. If it is a sub 5/10 minutes, you likely do need to use streaming. However, if you are comfortable with a bit longer (say 15 minutes) you should be able to do this in batch.

One option off the bat that would improve your e2e pipeline time would be to make your pipeline output incremental, this would expedite the ontology sync / indexing job.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-27T19:27:54.896Z updated=2024-11-27T19:27:54.896Z -->

Ack

Goal is definitely sub 10 minutes

I’m worried about E2E incrementality for maintainability purposes. It’s nice to have near E2E incrementality and then snapshot the backing dataset; it allows for more schema flexibility/filtering etc without crazy complicated code.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-11-27T20:25:48.341Z updated=2024-11-27T20:25:48.341Z -->

I think it can be doable with snapshot but will be hard. What is the scale of your datasets? How long do the pipelines currently take?

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-27T22:14:04.583Z updated=2024-11-27T22:14:04.583Z -->

Datasets/objects are relatively small by spark/highbury standards - ~a few hundred - ~1.5m rows

including ontology sync times, it takes ~15-20 minutes right now
