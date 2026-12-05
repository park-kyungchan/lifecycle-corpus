---
title: "How do I make sure my primary keys are unique?"
source_url: "https://community.palantir.com/t/307"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "5f50b165d171d52eb002941509581f3c933292b244a0a5ee760355ff3ed17307"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 13 regular posts); usernames omitted."
---
# How do I make sure my primary keys are unique?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T00:32:19.016Z updated=2024-06-03T00:32:19.016Z -->

When creating an object, I want to make sure any further data added to this object meets the primary key uniqueness criteria. How do I set such configuration so that any added object meets the pk condition.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T02:14:05.035Z updated=2024-06-03T02:14:05.035Z -->

Hey [user],

Let’s break this down by different ways to add new objects

1. 

Adding a new object using an ontology actions

  - In this case, a `[Actions] ObjectsAlreadyExist` error will be thrown if you try to create a new object with a duplicate primary key. So we take care of preventing duplicates for you here.

2. 

Adding a new object from a dataset build

  - If you are using OSv2 (Object Storage v2), if new rows are added to your dataset, and it results in duplicate values for the column being used as the primary key, then this will cause an indexing failure so the duplicate objects will not show up ([source](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes/)). However, this also means that other valid new dataset updates also does not show up - which you probably do not want. If you are using OSv1, no indexing failure will occur. Instead, a random row will be picked and this might change between syncs. Again, you probably don’t want this.

  - To prevent, duplicate primary keys during builds regardless of the object storage version being used, you can set up a data expectation that will fail if there are duplicate primary keys in your dataset-build. You can do this in [pipeline builder](https://www.palantir.com/docs/foundry/pipeline-builder/dataexpectations-overview/) or in [code repositories](https://www.palantir.com/docs/foundry/transforms-python/data-expectations-getting-started/#create-checks), depending on where you build your object-backing dataset.

3. 

Forcing Uniqueness

  - If what you want to do is force that every new row coming from your data source and every new object created by an action has a unique primary key, one way to do this is to use a UUID (Universal Unique Identifier). You can use an automatically generated UUID as the primary key value for every new object created or for every new row of data coming in from your data source. This is not guaranteed to be unique but the probability of a duplicate in sufficiently low for most purposes. However, be cautious when using these in dataset builds because the UUIDs might change between builds
