---
title: "Multi-Select in Ontology Actions only returning 1 derived value"
source_url: "https://community.palantir.com/t/223"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "75f00205e970599ea8a5ef27964b355786dc61d8e45a97a25464ce6c2b628000"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Multi-Select in Ontology Actions only returning 1 derived value

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-13T10:57:29.398Z updated=2024-05-13T10:57:29.398Z -->

Hi folks,

I’m trying to create an action wherein, upon selecting a subset of ‘Employee’ objects in the ‘Assignee’ field, the form returns their respective Employee IDs. This is to establish a correct link in the Ontology to an Employee dataset’s primary key in the back-end, while allowing the user to select an employee’s name instead of their ID on the front-end.

For clarity, the Employee ID field will be hidden to front-end users.

However, when selecting multiple Employee objects, only the employee ID of the first object is automatically returned. To retrieve all IDs, I have to manually click on the field and select all.

How do I rectify this?

[![Screenshot 2024-05-13 at 11.46.36](https://canada1.discourse-cdn.com/palantir/optimized/1X/0c35722eb21f2b814527e3bcc0812c1ecb9ec5b0_2_677x500.png)Screenshot 2024-05-13 at 11.46.36998×736 31.6 KB](https://canada1.discourse-cdn.com/palantir/original/1X/0c35722eb21f2b814527e3bcc0812c1ecb9ec5b0.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-16T19:54:33.609Z updated=2024-05-16T19:54:33.609Z -->

Hey! I think you can do this by [defining an action that adds a link](https://www.palantir.com/docs/foundry/learning-application-appdev-07/04/) between Employee and Employer. That way you don’t have to lookup the key and write it back to the dataset to link the two objects

[![Screenshot 2024-05-16 at 3.51.58 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/831707ffb07985d613346d0d9e12d6abd33c3038_2_690x358.png)Screenshot 2024-05-16 at 3.51.58 PM1576×818 56.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/831707ffb07985d613346d0d9e12d6abd33c3038.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-21T09:00:44.523Z updated=2024-05-21T09:00:44.523Z -->

What happens in the form here is that any parameter that get it’s options from an `Object set`, and the parameter is `required`, it will autopopulate with the value if there is only one available option to select. Any subsequent updates to the available object set will then not reset that value. Therefore as you select a first `Assignee` it will update with that one’s `Employee ID`, and any further selection will not updat ethe `Employee ID's`. For achieving this I recommend either defining a function that extracts this directly from just the selected assignees, or achieving this through the use of `default values` instead of relying on the default `object set`.
