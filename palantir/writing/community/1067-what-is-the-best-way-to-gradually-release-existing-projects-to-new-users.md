---
title: "What is the best way to gradually release existing projects to new users?"
source_url: "https://community.palantir.com/t/1067"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a71e40ca4d658fe240b9fa020ed4a35893cd1507370127dd83ed40bad7924608"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# What is the best way to gradually release existing projects to new users?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-19T14:57:40.064Z updated=2024-08-19T14:57:40.064Z -->

Hello,

A new department is joining Foundry and I will have a large number of new users on the platform. However, they aren’t approved to view existing projects yet (this will happen over the course of the next months).

I’d like to isolate them from the existing Projects more thoroughly than just not giving them Roles. Which approach would be better?

- Create a new Organization for the new users. Then, mark Projects with this Org as they are approved for the new department.

or

- Create a new Marking that only existing departments have access to and mark every Project. Then, gradually remove these markings from Projects which are approved for the new department.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-19T16:27:28.149Z updated=2024-08-19T16:27:28.149Z -->

Hey,

It’s hard to give a definitive answer to your question, as it will depend on your goals. Here are 2 relevant tradeoffs as you navigate the decision:

1. What is the ideal situation in the long-term?

If your 2 user populations are meaningfully different and should always be kept separate, then using organizations will be the better option. If the difference is only temporary as they get onboarded but not meaningful in the long-term, then you should not use organizations.

1. How important is total coverage of projects?

All projects have organization markings, so by using organizations you would guarantee that all projects have to be “triaged” between either (or both) of your organizations. Whereas with markings, you will not have to review each project to decide whether to apply your new marking or not. In particular, new projects won’t get marked automatically, and so you may not get coverage of everything with this approach.

From what I gather in your message, this sounds like a temporary measure - in which case I would pick markings.
