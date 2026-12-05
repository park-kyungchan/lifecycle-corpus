---
title: "AIP logic function execution is too slow"
source_url: "https://community.palantir.com/t/2803"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c5bc3ad2a12864e7632c0847422670d8c0592091376f1f23681a6baf6090e315"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (10 of 10 regular posts); usernames omitted."
---
# AIP logic function execution is too slow

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-06T16:27:03.611Z updated=2025-02-06T16:27:16.962Z -->

Hi everyone,

we have a latency sensitive workflow, and AIP logic function is currently a latency bottleneck

current latency

- we have llm blocks with single completion outputting strings, and creating objects with action blocks based on the string output.

- currently each action block is taking 5-6 seconds.

- there are 3 action blocks in the AIP logic function, and so total execution time is 45-60 seconds.

workflow

- we really want to bring this down latency to 10-20 seconds if possible.

- the aip logic function is executed real time in workshop by the end user. we cannot pre-run the functions due to workflow constraints (AIP logic function input is a combination of N products. there are millions of products. there are way too many potential combinations to pre-run and store)

curious if anyone had similar challenges or have any suggestions on how we can achieve 10-20 second latency

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-02-06T16:52:50.449Z updated=2025-02-06T16:52:50.449Z -->

Hey - I think you are on the right path with using single completion and understanding the blocks. It’d be worthwhile to understand which part of the logic is running slowly?

A few leading question:

- How long does each block take? Can anything run in parallel?

- Are you having the LLM call the actions or are you calling the action with an action block?

- When you run your action in code repo, do they take a long time? If so, can you write more efficient code? Can you call the actions in parallel?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-06T16:57:46.354Z updated=2025-02-06T16:57:46.354Z -->

- 

How long does each block take?

Action blocks are the biggest bottlenecks with 5-6 sec latency. all other blocks run in less than 0.5 secs

- 

Can anything run in parallel?

This is a great suggestion. I can explore breaking it up to multiple logic functions and parallelizing

- 

Are you having the LLM call the actions or are you calling the action with an action block?

LLM blocks output strings on single completion. Action blocks execute actions

- 

When you run your action in code repo, do they take a long time? If so, can you write more efficient code?

The actions are not function backed. The action creates an object based on given inputs, with no other side effects. I don’t see opportunity for optimization here.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2025-02-06T17:00:56.373Z updated=2025-02-06T17:00:56.373Z -->

One option would be to write a function backed action that writes all three actions at same time (this might be more efficient). Are you just modifying three objects or are you applying a lot of edits?

One way of running things in parallel that I have used is to import a few logics into a code repo as queries and calling them all inside of a Promise.all(). I am not sure how much this will help given the bottleneck appears to be the action.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-02-06T17:04:29.146Z updated=2025-02-06T17:04:29.146Z -->

> One option would be to write a function backed action that writes all three actions at same time (this might be more efficient). Are you just modifying three objects or are you applying a lot of edits?

This is actually a great suggestion. I’m creating 3 objects of the same object type

> One way of running things in parallel that I have used is to import a few logics into a code repo as queries and calling them all inside of a Promise.all(). I am not sure how much this will help given the bottleneck appears to be the action.

This will parallelize the action execution. I will try the async calls with Promise.all()

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-02-06T18:51:46.333Z updated=2025-02-06T18:51:46.333Z -->

Yea - note that all edits are stored and applied once at the end of the action, so there will still be some overhead but should help improve the perf.

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2025-02-07T09:31:49.323Z updated=2025-02-07T09:31:49.323Z -->

Another avenue to explore is if you can change to use a faster model for the LLM blocks. If you set up some [Logic Evaluations](https://www.palantir.com/docs/foundry/logic/evaluations-overview) (more guidance [here](https://blog.palantir.com/from-prototype-to-production-engineering-responsible-ai-3-ea18818cd222) and [here](https://blog.palantir.com/evaluating-generative-ai-a-field-manual-0cdaf574a9e1)) you can quantify precisely the change in behavior using different models and evaluate the tradeoffs between cost, speed, and accuracy for each block of your Logic.

Also, I’ll second @user with the general guidance to “factor out” anything that can be done deterministically from the LLM blocks into either Typescript Functions or other Logic blocks as they will operate much more quickly that having the LLM block determine and use a tool.

---

<!-- post 8 group=Palantirians admin=False moderator=False created=2025-02-07T17:54:27.255Z updated=2025-02-07T17:54:27.255Z -->

following the suggestions, I was able to bring down latency to ~5 seconds!

thanks everyone for the help

---

<!-- post 9 group=Palantirians admin=False moderator=True created=2025-02-07T17:55:20.703Z updated=2025-02-07T17:55:20.703Z -->

Amazing - can you share what helped you get it down so much? I think it might be helpful for others

---

<!-- post 10 group=Palantirians admin=False moderator=False created=2025-02-07T18:51:06.307Z updated=2025-02-07T18:51:06.307Z -->

mostly following recommendations in here and on slack

I created an ontology edit function in code repo. this functions calls the aip logic function.

the logic function doesn’t create objects anymore, but returns a list of structs, each struct representing an object that needs to be created.

objects created with the `Objects.create()` syntax in the FoO instead of using an ontology edit action.

object creations are parallelized with promises in typescript
