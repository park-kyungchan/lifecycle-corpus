---
title: "AIP Logic and Action Block - How to edit the Ontology?"
source_url: "https://community.palantir.com/t/644"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fc20f2b73a6b7a147de87fe30a10125f06b9fc5299f4c3d15bcd2ea07e083f1d"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# AIP Logic and Action Block - How to edit the Ontology?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-07-08T12:39:02.173Z updated=2024-07-08T12:39:02.173Z -->

I’ve created an AIP Logic that does some processing and then execute an [Action Block](https://www.palantir.com/docs/foundry/logic/getting-started/#apply-action-block).

*[From documentation:]*

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/71ae29d65043419a826fc5810d8b145373cac7d9_2_690x278.png)image887×358 37.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/71ae29d65043419a826fc5810d8b145373cac7d9.png)

When I call this AIP Logic function from Workshop, my Ontology is not edited. Why ? How can I make the AIP Logic to edit the Ontology ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-07-08T12:49:50.480Z updated=2024-07-08T12:51:31.923Z -->

To edit the Ontology, you should have a button in Workshop that will call an Action, that calls the AIP Logic function, that will potentially trigger other Actions.

So you need to do:

`Action [1] > AIP Logic function [2] > Actions board that calls other Actions [3] etc.`

The core rule is that you need the top context to be an Action. This top Action [1] will be the one in charge of recording the edits to the Ontology.

If you call the AIP Logic function directly, **edits won’t be saved**. The Action Board (despite its name) won’t actually edit the Ontology, but return a list of Ontology edits, the same way calling a Function on Ontology (FoO) won’t directly edit the Ontology.

Core Action [3] that creates an Object instance:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/fd251d5ee716bfc44e7f35c569080f9108087adb_2_689x185.png)image1194×321 21.1 KB](https://canada1.discourse-cdn.com/palantir/original/1X/fd251d5ee716bfc44e7f35c569080f9108087adb.png)

Example of AIP Logic [2] that calls an Action [3].

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/871cdeacd3dd5a7d2acfd756c52fced2ece63209_2_690x449.png)image1075×700 30.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/871cdeacd3dd5a7d2acfd756c52fced2ece63209.png)

A wrapper Action [1] that will call the AIP Logic [2]:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ba25ae1e88db914b8eb0de21b49b64bacb9f5e6a_2_690x194.png)image1208×340 21.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ba25ae1e88db914b8eb0de21b49b64bacb9f5e6a.png)

And then in Workshop, calling the wrapper Action [1]

![image](https://canada1.discourse-cdn.com/palantir/original/1X/37f78d6ba21a57f9ae64e368851170f7fef7d19d.png)
