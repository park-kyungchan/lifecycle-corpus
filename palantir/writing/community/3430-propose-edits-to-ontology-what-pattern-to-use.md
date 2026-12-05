---
title: "Propose edits to ontology - What pattern to use?"
source_url: "https://community.palantir.com/t/3430"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-04-07"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7ad1ac4bd0dc55fecfaef84e6ffeb41f2ba98b33cf2468a246543950dce2d662"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Propose edits to ontology - What pattern to use?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-04-07T15:39:32.284Z updated=2025-04-07T15:39:32.284Z -->

I would like my users to be able to propose edits to the ontology.

I don’t want them to edit the ontology right away. I kind of want to stage the changes and then someone to approve those edits.

I could double up the number of object types I have, but that’s a bit tedious.

Also, it means that if 2 concurrents edits happen at the same time, I would most likely loose one of the edits (how would I know which properties to pull from which edit ?).

Any idea/way to do this in a better way ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-04-08T17:01:16.139Z updated=2025-04-08T17:01:16.139Z -->

Hi @user ,

There are two ways you can do this. The first one is available today but will be outdated once the second option becomes available.

(1) Using ontology roles and ontology proposals. You can make all of your users “Viewers” on the ontology resources. This will mean that they will have to go through an ontology proposal to make modifications to the ontology. In terms of approvals, a change to an ontology resource can be approved by anyone with editor permissions.

(2) Using Foundry branching and project-level resource protection. We will be introducing project-level approval policies, and resource-level protection statuses. This means that if you mark a resource as “protected”, any changes to this resource will have to go through a branch, and will have to be approved according to the approval policy that is set at the project level. An example of an approval policy can be “require at least 2 approvals from {multipass group} AND do not allow self-approval”.

The second option is currently under development.

---

<!-- post 3 group=Palantirians admin=False moderator=True created=2025-04-09T06:12:56.569Z updated=2025-04-09T06:12:56.569Z -->

Thanks for the precise answer about Object type !

Sorry, I was unclear: I meant proposals on objects instances.

Aka, for example, I have a “Cars” Object Type, and a “car 1” object instance belonging to this object type. A user needs to propose we make a change to “car 1” (e.g. change the color).

This kind of change cannot be “staged”, so I would need to create a second “Cars (proposal)” Object Type, and let the user fill properties, and then write a function which I’ll need to maintain to “map” the proposal’s properties to the real ones.
