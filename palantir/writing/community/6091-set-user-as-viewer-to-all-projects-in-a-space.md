---
title: "Set user as viewer to all projects in a space"
source_url: "https://community.palantir.com/t/6091"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "301efbe9eec2ed020a0c1939b6bb364adba67b1bdc7d5a2578a0203e85f27f20"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Set user as viewer to all projects in a space

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-02-24T15:41:04.695Z updated=2026-02-24T15:41:04.695Z -->

double checking an AI-FDE answer

question was “is there a way to set a user to view all projects in a namespace”,

paraphrased answer was:

- 

no automatic way for a given space:

  - space permissions in control panel are for space primitives (like creating new projects)

- 

manual ways only via project level access

  - set a user’s view permissions to the project manually OR create a group, add user to it and set group’s permissions to the project manually

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-02-25T17:51:14.439Z updated=2026-02-25T17:51:14.439Z -->

Hey @user !

The only way to do this would be to:

1. Create a project template that grants that user (and no one else) the Owner role on the project

2. Only allow creation of project with that project template

3. Only allow that user to create projects

This means all projects are controlled by that user. If ownership is granted to any other principal they could remove your user from being able to see that project which would break the restriction posed by your question.

You could substitute the word user with group to cause the same effect.

There’s of course home folders. If they are enabled in your stack, your user won’t have access to them as they exist on a per user basis.
