---
title: "Dynamic Expressions in Automation"
source_url: "https://community.palantir.com/t/3234"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-03-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ae629e5f8ef92228226c12e742cabcca7b175f49404b6c8b384a313cf121d19e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Dynamic Expressions in Automation

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-03-20T14:19:50.750Z updated=2025-03-20T14:19:50.750Z -->

Hi all,

I’m new to Foundry and trying to use automate for the following:

1. Run over all of a particular object type and see if the value of a particular property is in certain ranges

2. Create a new object of a different type, with its properties based on the range of the original object’s property

For example, look at every object of type XYZ, and make an object of type ABC with property a being set based on property b in XYZ.

I’ve tried using:

Condition: Run on all objects

Action: Create object

But then the options for the parameters for that action seem just to be static, or just the exact value of a property in the original object.

Thanks in advance for any assistance ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-03-21T11:08:16.895Z updated=2025-03-21T11:08:16.895Z -->

Welcome to Foundry ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)

This sounds more like a data pipeline than an automation; feel free to share more specifics, but I would set up a Pipeline Builder pipeline starting from the input dataset (assuming no edits; use the materialization dataset if there are edits) for object type XYZ.

Do your filtering and any other transformation necessary and then create an output dataset (or directly create the Object Type ABC) from Pipeline Builder.

You can then schedule this pipeline to run whenever the input dataset is updated, so they stay up to date.
