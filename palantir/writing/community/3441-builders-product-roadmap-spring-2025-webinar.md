---
title: "Builders Product Roadmap Spring 2025 Webinar"
source_url: "https://community.palantir.com/t/3441"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5aa1c9d7df40be965c8a6052f295f05d26ee7d17178da0f7e26f011b77bdf37a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=True moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (11 of 30 regular posts); usernames omitted."
---
# Builders Product Roadmap Spring 2025 Webinar

---

<!-- post 1 group=Palantirians admin=True moderator=False created=2025-04-08T10:43:42.917Z updated=2025-04-08T10:50:24.149Z -->

Palantir is hosting a Builder-focused Product Roadmap Session that covers the high level overview of upcoming product capabilities and focus areas. This session will start with an update on our communication channels and investments into the Palantir builder community, followed by strategic product areas of focus and demonstrations of the new features.

Please use the below forum to provide your topics of interest ahead of the webinar, and to ask questions during the session which we will use for Q&A at the end of the presentation.

*Please note this session is invite only for Palantir for Builders customers.*

---

<!-- post 18 group=Palantirians admin=False moderator=True created=2025-04-29T16:12:55.355Z updated=2025-04-29T16:15:08.371Z -->

Hope you were able to watch the roadmap today, I covered some new updates from Pipeline Builder and Workflow Builder. Please keep an eye on the platform announcements here for more: [https://www.palantir.com/docs/foundry/announcements/](https://www.palantir.com/docs/foundry/announcements/)

---

<!-- post 19 group=Palantirians admin=False moderator=True created=2025-04-29T16:14:17.902Z updated=2025-04-29T16:15:25.268Z -->

Hope you were able to catch the roadmap today, the features I showed and more are announced [here](https://www.palantir.com/docs/foundry/announcements/#introducing-aip-agent-studio-ga). Additionally, check out the “aip agents” examples in platform using the Examples (Build with AIP) application.

---

<!-- post 20 group=Palantirians admin=False moderator=True created=2025-04-29T16:17:52.376Z updated=2025-04-29T16:17:52.376Z -->

Hi Luke, thanks for your question. 1) Right now the Pipeline Builder text nodes float on the pipeline but please create a new Community post to request for this to be linked to other nodes and what your use case would be for that feature. 2) Thanks, Palantir hasn’t adjusted any pricing based on these investments.

---

<!-- post 21 group=Palantirians admin=False moderator=True created=2025-04-29T16:19:37.337Z updated=2025-04-29T16:19:37.337Z -->

In general, products need to become GA and stable before being supported by DevOps/Marketplace. If you have a specific feature you have questions about us supporting, please create a new Community post and I’m happy to send someone from the PD team your way!

---

<!-- post 22 group=Palantirians admin=False moderator=True created=2025-04-29T16:24:29.316Z updated=2025-04-29T16:24:29.316Z -->

Unzip is available in Pipeline Builder for file transformations, it is in beta so please reach out to your Palantir rep for switching it on!

---

<!-- post 23 group=Palantirians admin=False moderator=True created=2025-04-29T16:25:05.153Z updated=2025-04-29T16:25:05.153Z -->

[https://www.palantir.com/docs/foundry/announcements/#introducing-aip-agent-studio-ga](https://www.palantir.com/docs/foundry/announcements/#introducing-aip-agent-studio-ga)

---

<!-- post 24 group=Palantirians admin=False moderator=True created=2025-04-29T16:25:15.274Z updated=2025-04-29T16:25:15.274Z -->

[https://www.palantir.com/docs/foundry/announcements/#introducing-aip-agent-studio-ga](https://www.palantir.com/docs/foundry/announcements/#introducing-aip-agent-studio-ga)

---

<!-- post 25 group=Palantirians admin=False moderator=True created=2025-04-29T16:29:10.409Z updated=2025-04-29T16:29:10.409Z -->

[https://www.palantir.com/docs/foundry/foundry-branching/overview/](https://www.palantir.com/docs/foundry/foundry-branching/overview/)

---

<!-- post 26 group=Palantirians admin=False moderator=False created=2025-04-29T16:57:50.231Z updated=2025-05-05T17:25:52.363Z -->

Here’s what we’ve got as planned work for the next few months - standard caveats apply around shifting priorities and difficult-to-estimate timelines, etc…

- Adding support to Functions

- Adding support to Object Explorer

- Adding support to Workshop. For this, we’ll also be working on aggregations across an interface, as well as searcharounds using interface link constraints. Both of those improvements will also expand the available functionality within OSDK.

If you’d like to play with them now, I highly recommend spinning up a Dev Console app and using OSDK with a recent Typescript generator. There was also a talk in DevCon 1 that gave some examples: [https://www.youtube.com/watch?v=WIrdAMwh51o](https://www.youtube.com/watch?v=WIrdAMwh51o). Another public example to point to is our Defense OSDK, which is built entirely with Interfaces: [https://www.palantir.com/defense/sdk/](https://www.palantir.com/defense/sdk/)

The beta flag at this point for Interfaces is more about feature completeness than stability. Everything which is already released is quite stable and is used in production at a number of customer deployments, so don’t let that beta flag hold you back!

---

<!-- post 29 group=Palantirians admin=False moderator=False created=2025-04-29T20:24:23.673Z updated=2025-04-29T20:24:23.673Z -->

Hi Gena,

Two things for your questions:

First, I think outputting evals results to a dataset already exists!

See [Evals results dataset](https://www.palantir.com/docs/foundry/logic/evaluations-results-dataset/) for details.

Second, yes we have a couple things in the works for alerting on execution latency:

1. an executions datasets where you can ontologize objects and create Automations on performance thresholds, and

2. a tracing functionality that’s built on an internal framework that can be extended to handle monitors too.  It’s the same backend as pipelines [have](https://www.palantir.com/docs/foundry/maintaining-pipelines/monitoring-views-intro/)

Stay tuned for updates on those latter two.

Hope those are helpful!
