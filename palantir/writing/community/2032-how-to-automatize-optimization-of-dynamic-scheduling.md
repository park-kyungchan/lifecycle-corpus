---
title: "How to automatize optimization of Dynamic Scheduling?"
source_url: "https://community.palantir.com/t/2032"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-27"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4bd36c546aab4243bebb84d4b8e38b7c8843b5dfb7e4c46deb161a484e5fd9b0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to automatize optimization of Dynamic Scheduling?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-27T10:41:38.021Z updated=2024-11-27T10:41:38.021Z -->

I’ve setup an application where users can perform edits to existing schedules via the Dynamic Scheduling application.

https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-overview/

However, I would like to automatize part of this work, or even all of it.

How can I provide suggestions of better schedules ? Can I provide an optimal schedule from there ? What are the strategies to apply ? Is there something I can use in the tooling available ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-12-16T21:11:00.757Z updated=2024-12-16T21:11:00.757Z -->

Hi @user !

Sorry for the late reply.

High-level, automatically assigning your schedule would require some “rule set” (i.e. an algorithm or an optimization model) to determine what is the best place to assign x and at what time. You would pass your “things” to assign into this “rule set”, and have the rule set edit the “things” with their assigned time/place.

Generally, this could be:

1. An algorithm - greedy or a simple if/else. You could have this algorithm be defined in Typescript functions and call it in Workshop via an Action. Or, you could have this algorithm be defined in a pipeline and manipulate the data that populates the object(s).

2. An optimization model - this could be a linear model like OR-tools, for example. You could build this model outside (or inside Foundry…like in Foundry VS Code!) and import as a docker container to [Compute Modules](https://www.palantir.com/docs/foundry/compute-modules/overview). The model’s endpoints can be used in Typescript functions to call your model and interact with Ontology. You can then call your model in Workshop via an Action backed by one of those functions.

What sort of scheduling are you doing? Do you mind describing what type of assignment you’d like to achieve? Is this people to shifts, for example?

Best,

Molly
