---
title: "How to skip the \"login to Foundry\" with hosted application on first access?"
source_url: "https://community.palantir.com/t/162"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "73176b917f6176273a60c45b740b7a88b552c8fd1884e5404e1314146694db18"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to skip the "login to Foundry" with hosted application on first access?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-26T11:39:16.994Z updated=2024-04-26T11:39:16.994Z -->

I’m using the [Ontology SDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview/) to build my [own React application](https://www.palantir.com/docs/foundry/ontology-sdk/deploy-osdk-application-on-foundry/), hosted on Foundry.

When users access the application for the first time, they get prompted with a OAuth Authorization page, requesting them to authorize my third party application to OAuth with Foundry.

![image](https://canada1.discourse-cdn.com/palantir/original/1X/00fbb63b78de4d136e07fe3520265a4c5c787c59.png)

Can I avoid this step ? Is there a way for my users to get logged-in without having to click a button ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-26T11:41:52.389Z updated=2024-04-26T11:41:52.389Z -->

**For application using the user’s permissions:**

It is not possible to skip this step, as this is part of the OAuth workflow.

In other words: it isn’t possible to skip the login screen if you’re using the “Authorization code grant” OAuth flow (where access to ontology data is restricted by the logged in user’s permissions)

**If the application has its own permission** (aka, like a service user) and is not using the end user’s permissions, then this step is not needed.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/f9c22ce350434e3eeae957b6e0d3dab777b1d54d_2_690x466.jpeg)image1920×1298 97.5 KB](https://canada1.discourse-cdn.com/palantir/original/1X/f9c22ce350434e3eeae957b6e0d3dab777b1d54d.jpeg)

In other words: by using the “Client credentials grant” OAuth flow, you’d be able to skip the login screen here but then that means ontology access isn’t scoped to any particular user, and instead depends on the application’s access (its service user)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-04-26T11:57:10.661Z updated=2024-04-26T11:57:10.661Z -->

This step is called the user consent step, where as part of the OAuth flow, users are being presented with the set of operations the application is going to use on their behalf.

You can bypass this step for the entire organization using the enablement setting in control panel.

[![image](https://canada1.discourse-cdn.com/palantir/original/1X/39b17a8a69f425c5fefe0155bd881050f766eb1f.png)image713×145 8.57 KB](https://canada1.discourse-cdn.com/palantir/original/1X/39b17a8a69f425c5fefe0155bd881050f766eb1f.png)

Note this will not skip the login step but will skip the consent step.
