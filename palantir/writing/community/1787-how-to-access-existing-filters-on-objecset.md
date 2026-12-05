---
title: "How to access existing filters on ObjecSet?"
source_url: "https://community.palantir.com/t/1787"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f80a2ecbc73f51824a3b4e67a35395d0cb14bf1594f404ff5d6d80a5026a0a2e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# How to access existing filters on ObjecSet?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-07T11:00:30.328Z updated=2024-11-07T11:02:31.990Z -->

Hello,

How can I access the existing filters applied on an Object Set?

My application filters “Assets” by linked Objects. I’m using the Exploration search bar in Workshop to do this. However, I’d also like to extract the linked object filters and actually apply them to the linked objects in a separate object set.

Example:

- take Assets and related Components

- filter to Assets with Components where colour is red or blue

- ![:white_check_mark:](https://emoji.discourse-cdn.com/apple/white_check_mark.png?v=12) get correctly filtered Assets

At this point things get tricky. I’d like to:

- extract the filters applied on the linked Components (colour is red or blue)

- apply this filter to all Components

- get the Components which are red or blue

Best,

Aron

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-07T11:54:36.605Z updated=2024-11-07T11:55:08.833Z -->

hi,

For the ontology you described Assets → Components, we recommend configuring two FilterLists widgets:

```
- FilterList for Components
  outputs: componentsFilter

- Variable:  assetsFilteredByComponentFilter
  input: assets
  linkedObjectFilter: componentsFilter

- FilterList for Assets
  input: assetsFilteredByComponentFilter
  outputs: assetsFilter

```

this way you have both the filter for the components and assets available to you

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-07T12:05:07.174Z updated=2024-11-07T12:05:07.174Z -->

Is there any way I can check whether a filter is applied? (this way I can avoid evaluating filters that haven’t been set)

Are filters on linked objects just intersections in the backend? I’m afraid that the number of intersections I’m doing will make the workflow very slow.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-11-08T15:02:17.848Z updated=2024-11-08T15:02:17.848Z -->

when passing an empty filter to filter by linked objects, the objects will be filtered by existence of a link

we have a feature request tracking a variable transform that would check if a filter variable is empty, right now the best way to do this check is via checking if an objectSet is empty. You can create an objectSet that is base objectSet minus filtered objectSet, if the resulting objectSet is empty then the filter was empty.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-11-13T20:36:40.400Z updated=2024-11-13T20:36:40.400Z -->

@user, the Workshop team just started a project to allow builders to access and manipulate the contents of an Object Set Filter variables within Workshop’s front-end variable transformation system. So, help is on the way here, and there should be a series of first-class options for this within the Workshop front-end in the next few months.
