---
title: "Data Connection Source Creation Perms"
source_url: "https://community.palantir.com/t/702"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-11"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "363a1a1597d74331bc743dda280050cdecb6f7cc13059fd3027a323c4630aaf0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Data Connection Source Creation Perms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-11T18:37:10.247Z updated=2024-07-11T18:37:10.247Z -->

is there no workflow permission set in control panel to control who can create sources in data connection? Sometimes I want people to be able to create a sync, or explore a source, but i don’t want them to be able to create a new source. We want to open up a training space where people can go and experiment with the different apps (data connection being one of them) but we’re afraid that in doing so people will try to connect to sensitive DBs in the training space which is currently shared by multiple organizations. is there any foolproof way to democratize access to the data connection app without democratizing access to source creation?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-17T00:00:53.871Z updated=2024-07-17T00:00:53.871Z -->

One approach here would be to create a custom role that allows for users to work in those projects without the ability to create and save data connection sources. The role management UI can be found under the Roles tab of the platform settings page.

First, you can choose whether to create your own role set or use an existing role set. If this is a custom set of permissions you need to keep limited to your particular organization, it may make sense to create a new role set. If you’re comfortable with this role being discovered by administrators when configuring role permissions on default projects, you can add this in the “Project Defaults” role set.

See more information about role sets here: https://www.palantir.com/docs/foundry/platform-security-management/manage-roles/#role-sets.

From there, you can create a role such as “Editor without Data Source Admin” within your chosen role set. You can model this role after the existing “Editor” role from the Project Defaults role set. Then go to the Data Connection section of the role and **unselect** all permissions required to manage a source, such as “Administer Source” and “Edit Source”. These permissions can be found in this section here:

![image](https://canada1.discourse-cdn.com/palantir/original/1X/3bc677cca37e4b267b0fd3940ccda76e71a22beb.png)

Check out this documentation here for more detail about how to create this custom role: https://www.palantir.com/docs/foundry/platform-security-management/manage-roles/#creating-a-custom-role

Once you have this new role created, you can assign this role to the group of users on the desired projects so that they cannot create sources within your training space.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-17T22:30:20.396Z updated=2024-07-17T22:30:20.396Z -->

I see, so it seems that creating a data connection is a permission that is granted on the Project level, and that therefore there is no way to limit a users ability to create a new connection/sync assuming that they can create their own project (and grant themselves owner permissions) other than denying them access to the Data Connection application itself via Control Panel?
