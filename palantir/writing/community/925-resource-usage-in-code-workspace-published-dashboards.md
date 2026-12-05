---
title: "Resource Usage in Code Workspace Published Dashboards"
source_url: "https://community.palantir.com/t/925"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-05"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2a76d95503e7002bf844b13df5271b03e0659a57017ef7f68e646853995b3288"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Resource Usage in Code Workspace Published Dashboards

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-05T02:05:56.222Z updated=2024-08-05T02:05:56.222Z -->

I understand per [https://community.palantir.com/t/shared-resource-model-in-code-workspaces/469](https://community.palantir.com/t/shared-resource-model-in-code-workspaces/469) that when multiple users access a Code Workspace “directly,” they each receive their own isolated session, which separately consumes compute resources (so five users accessing the same Code Workspace at the same time uses five times as much compute as one user).

However, what is the behavior when multiple users access a published Dash or Streamlit dashboard? Is there a single shared session that spins up when the first user opens the dashboard and spins down when the last user closes the dashboard, or is the model identical to other Code Workspace workflows, with compute usage increasing linearly with the number of simultaneous users?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-22T15:46:44.456Z updated=2025-01-22T15:46:44.456Z -->

Hi [user]!

Apologies for the late reply here. To answer your question, the resource usage model for Dash / Streamlit / Shiny Applications is the **same** as the model for workspaces (e.g. Jupyter / RStudio / VSCode). Each user viewing a published application, like Dash, Streamlit, Shiny etc will receive their own session - two users will not be cohosted into the same session.

So yes, to answer the latter part of your question, compute usage **would** increase linearly with the number of simultaneous users.

Hope this helps!
