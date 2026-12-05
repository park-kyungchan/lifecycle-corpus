---
title: "Is it possible to grant a group a specific role on a full namespace's projects?"
source_url: "https://community.palantir.com/t/328"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6b87948e5f7e958a73462e7115c92961089fe083d1543afacb658033c40e59bb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is it possible to grant a group a specific role on a full namespace's projects?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-04T07:43:41.596Z updated=2024-06-04T07:43:59.739Z -->

I want specific users (e.g. Admins, but could be other groups) to have specific roles (e.g. Viewer, Editor) on all projects in a specific namespace.

The reasoning is that when new projects are created, those groups automatically get the permission expected and no manual intervention is required to explicitly grant those groups their permissions on new projects.

Is it possible ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-04T13:16:55.190Z updated=2024-06-04T13:16:55.190Z -->

There is no currently supported way of automatically granting roles as a new project is created. We are aware that some governance setups would benefit from this feature and the product team is exploring suitable solutions. For enterprise customers only, there is a project bootstrapping tool that may be configured upon request after a review of the customer’s governance requirements.
