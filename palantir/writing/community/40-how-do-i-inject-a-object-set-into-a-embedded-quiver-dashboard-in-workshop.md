---
title: "How do I inject a Object set into a embedded quiver dashboard in workshop"
source_url: "https://community.palantir.com/t/40"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-03-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a231676b916fb023c490c7407674b062feb27e070d36d29e4bb140b8ddde6fad"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How do I inject a Object set into a embedded quiver dashboard in workshop

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-03-08T14:09:09.318Z updated=2024-03-08T14:09:09.318Z -->

I want to use a object set defined in workshop ( via filters ) and then use that input in a quiver dashboard.

1. How do I setup quiver to accept the object set ?

2. How do I send the object set to quiver.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-16T09:35:09.028Z updated=2024-04-16T14:35:49.052Z -->

Create a Quiver dashboard, set the object set as input to the dashboard and embed it inside the workshop. Detailed steps:

- When you start your Quiver analysis, import object sets using the objects option in “Add Data” header and start your analysis from there.

- From your Quiver analysis, create a Quiver dashboard and add the required Quiver cards.

- Choose the input to the Quiver dashboard. Use the object-set as the input. Refer the [Quiver dashboard documentation](https://www.palantir.com/docs/foundry/quiver/dashboards-create/#define-your-dashboard-inputs-and-outputs).

- Publish the dashboard.

- From the workshop add the Quiver Dashboard widget. In the widget configuration, select the Quiver dashboard you just published.

- The configuration will automatically show the inputs the dashboard needs.

- Pass the filtered object set variable (assuming you have created an object-set variable in the workshop) from your workshop as an input to the Quiver dashboard.
