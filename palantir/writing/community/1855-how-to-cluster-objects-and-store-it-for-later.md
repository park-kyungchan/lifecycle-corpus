---
title: "How to cluster objects and store it for later?"
source_url: "https://community.palantir.com/t/1855"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ee2e137f5709dc0726b30cc691529c21d0268e59acfeb3bab0939a8f2a6844ba"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How to cluster objects and store it for later?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-12T18:58:48.722Z updated=2024-11-12T18:58:48.722Z -->

I have a bunch of Objects instance of a specific Object Type (e.g. “Customers”). I want to create cohorts of those objects (e.g. clustering of the type of customers that buy from my business).

I could do this clustering automatically via some model, but I would like to leave the possibility for users to create clusters manually.

What are the alternatives to create those clusters manually ? How can I store them ? Which limit will I hit ?

My ideas:

- “Free form analysis” widget in Workshop - This allows me to have an object set of Objects Instances, … but what can I do with it ? I can’t store the object_set_rid in a variable ? So I should create a new “cluster” and link it to the object instances ?

- Rules Widget - same thing, but here it will store the rules, which can then define the Object sets dynamically, and so could be used later ?

- I can’t store filters directly - to my knowledge - as a string (for example a json-serialized filter)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-11-15T20:02:11.079Z updated=2024-11-15T20:02:11.079Z -->

A few other options:

- 

Exploration: You can save an [object exploration](https://www.palantir.com/docs/foundry/object-explorer/save-explorations/) from object explorer (or quiver I believe). The saved object exploration can then be used as an input to an automation or in some other apps.

- 

Property: Add an edit-only property to the object. You can then use an automate to run a function to assign each object to a cluster based on some parameters.

- 

Object: You could make a new object (B) called a cluster. You could then link via an action a bunch of the objects (A) to it.
