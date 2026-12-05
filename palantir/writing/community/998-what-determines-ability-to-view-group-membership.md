---
title: "What determines ability to view group membership?"
source_url: "https://community.palantir.com/t/998"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "c80e96987a9b7815ca9d7f10f8fc1e5896821189b36cd9956e1c7f1e1dd4d271"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 7 regular posts); usernames omitted."
---
# What determines ability to view group membership?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-12T08:54:56.460Z updated=2024-08-12T08:54:56.460Z -->

Hi,

When you go directly to a group page under `Platform Settings -> Groups`, what determines what you see under `Members`?

You might see one of these:

- `People who are members of this group <list of visible members>` or `No visible users are members of this group.` - I assume this means you do have the permission to view group membership (although you might lack permission to view individual users who are in this group).

- `You do not have permission to view the members of this group` - I assume this means you don’t have permission to view group membership.

**The question is what determines which of the 2 you see, e.g. what is the default permission (for your Org and for other Orgs) and what could explicitly grant you that permission if you don’t have it by default?**

For example, under `Platform Settings -> Organizations -> Organization Permissions`, you can explicitly grant a user/group the permission `View group membership`. In `Control Panel -> Organization Settings -> Organization Permissions`, you can grant the role `Organization settings viewer`.

I have examples where users of Org A can view group membership without having any of these permissions explicitly, neither for their own Orgs nor Orgs that they’re guest members of.

And examples of users of Org B cannot view group membership of any group, including ones they’re member of.

Is there any other permission that determines ability to view group membership?

Thanks!

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-12T17:43:11.983Z updated=2024-08-12T17:43:11.983Z -->

Currently we’re in a transitional period where both `Platform Settings -> Organizations -> Organization Permissions` and `Control Panel -> Organization Settings -> Organization Permissions` work. The Control Panel setting is recommended moving forward.

The only other ways to view group membership that I’m aware of are (1) the `Organization Permissions -> Manage membership` organization permission also grants view group membership; (2) the group is an internal group (created in-platform) and the user explicitly has “Manage permissions” or “Manage membership” on that group; (3) the user is a platform admin/granted the permissions through config overrides.

If you’re seeing different behavior, that should probably be an issue or support ticket.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-08-13T12:01:34.381Z updated=2024-08-13T13:54:02.895Z -->

Thanks for the response!

So am I understanding correctly that the default is that a regular user would not be able to view group membership, and it needs to be specifically granted via one of the avenues you mentioned?

(we’ll double-check the setup and if we still can’t figure it out, we’ll open a ticket)

EDIT: @user Mystery solved: we have a legacy override in the config that grants this permission ![:sweat_smile:](https://emoji.discourse-cdn.com/apple/sweat_smile.png?v=12)

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-08-14T07:26:10.959Z updated=2024-08-14T07:41:14.400Z -->

Hi @user , “View group membership” governs whether a user can see *members* of the group or not. This is different from whether a user can see a group or not (ie the existence of the group).

To see that a group has a given member, you need to both be able to have View access on the group, View access on the user, and View group membership.

EDIT: to answer your question: It would be (1), but the users would not be able to see members of those groups.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-08-14T07:39:44.024Z updated=2024-08-14T08:10:44.231Z -->

Hi @user , the legacy override I was referring to is something that was configured in the backend before this setting was available in the frontend, ie. Control Panel. On our stack, the override will be removed and configured in Control Panel instead (as this was the desired behaviour).

It would only be on your stack if (1) it was explicitly set in agreement between Palantir and Platform Admins, and (2) the stack is older than this configuration option existing in the frontend.
