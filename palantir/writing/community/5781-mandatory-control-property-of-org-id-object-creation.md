---
title: "Mandatory Control Property of Org Id - Object Creation"
source_url: "https://community.palantir.com/t/5781"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-01-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d02e7c5d4cf241dfc3e4ef16216776a0656d16a00e3187df8238120a46bfb9b4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Mandatory Control Property of Org Id - Object Creation

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-01-06T14:32:29.467Z updated=2026-01-06T14:32:29.467Z -->

Hey theree, I am working on converting a use case to be RV friendly the idea is to have a [Mandatory Control](https://www.palantir.com/docs/foundry/object-link-types/mandatory-control-properties) property with Allowed Org beign configured. I can’t figure tho how to set that property and populate it with an Action. I know that orgs are not supported in Action Form as the drop down would only let you select a Marking not an Org. I was trying to make a TS function for this to populate that property based on User attributes of Org RID, but I am facing some TS issues on types that i cant figure out.

Did anyone manage to do a similar setup here?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2026-01-08T14:05:04.596Z updated=2026-01-08T14:05:04.596Z -->

To set the property, you can modify the base type to a mandatory control property. I am not sure on the second part,  I have not tried to back the action with a function.

[![Screenshot 2026-01-08 at 9.01.05 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e12d643c2fb8755cb08953fd06ce5084dd079959_2_346x500.png)Screenshot 2026-01-08 at 9.01.05 AM742×1072 47.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e12d643c2fb8755cb08953fd06ce5084dd079959.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-01-08T14:14:12.485Z updated=2026-01-08T14:14:12.485Z -->

Yep already have that, but there doesnt seem to be a easy/decent way to populate that property when it comes to a Org Marking Id.

Action Forms don’t support it, they only support simple Markings, and function TS or Python don’t have APIs to get that information based on a User. You could get the Org RID, but then there is no way to convert that to the Org Marking Id.

The only work around i got to so far, was have a Object Type hold that mapping of Org Id <> Org Marking Id, use a input of user id to get that Org RID from the user attributes and then do a ontology search. Seems a very hacky way to set up a security property tho
