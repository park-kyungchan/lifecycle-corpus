---
title: "Periodically Updating a Dataset Circular Dependency"
source_url: "https://community.palantir.com/t/5198"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-10-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "478c4594a2f19ac8d76a8d27b6eaded9c923e3edf9eeddf9b32b5a987862261f"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Periodically Updating a Dataset Circular Dependency

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-10-06T20:45:03.720Z updated=2025-10-06T20:45:03.720Z -->

Is it possible to update an existing dataset based on the input of an existing one through pipeline builder? I have a dataset that backs an object that I need to periodically update depending on if I get new data from a different dataset. Would I be able to leverage pipeline builder for that? Not sure because I would need to use the output dataset as the input dataset to compare updates so that would be a circular dependency that it won’t let me build.

Basically I am wondering if anyone has updated a dataset that backs an object based on the values in a separate dataset? I don’t think I can use pipeline builder/data transforms because the output dataset would technically be compared the input dataset as well. I was thinking the best way to do this would be to create an object with the incoming dataset and then have an automate run on a action/function that creates new objects which are backed by the original dataset as I need it, just that seems like a messy solution.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-10-13T20:01:37.708Z updated=2025-10-13T20:01:37.708Z -->

If I’m understanding you correctly, schedules can handle this situation for you. I attached an example of a fusion-backed dataset (raw_current…Table3) being the trigger for a plaid_transaction dataset that runs every time the Table3 dataset updates. The transaction dataset also happens to have a separate schedule.

In this instance, I set up the schedule, but when it was supposed to trigger it ignored the trigger because the actual inputs to the transaction dataset were all up-to-date, so it’s intelligent, if that’s something you were asking. There is also an option to force-build on this trigger if you would like.

Separately, I have done this process before with a loop that leverages schedules, materializations, actions and Automate to update a trigger dataset after that trigger dataset starts the whole process, but it sounds like you may not need that flow for this process.

[![Schedule Trigger](https://canada1.discourse-cdn.com/palantir/optimized/2X/7/78b416fddd10cf53c0cf73a5c4da6767c7e1ad27_2_690x394.jpeg)Schedule Trigger1920×1097 106 KB](https://canada1.discourse-cdn.com/palantir/original/2X/7/78b416fddd10cf53c0cf73a5c4da6767c7e1ad27.jpeg)
