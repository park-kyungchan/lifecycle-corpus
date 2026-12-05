---
title: "Is it possible to break the chain on lineage-aware retention policies?"
source_url: "https://community.palantir.com/t/670"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-07-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "382ebe504d5152cc586df77a73356a29799b65e93e054a2605693ddf9aba8b30"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Is it possible to break the chain on lineage-aware retention policies?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-07-09T14:25:44.561Z updated=2024-07-09T14:25:44.561Z -->

Hey, I have a pipeline where the source data can sometimes contain sensitive data and I need to make sure that that sensitive data isn’t kept on Foundry.

I know that one option is to set up a lineage-aware retention policy to keep only the latest transaction. However, I have a pipeline downstream that I need to keep for monthly KPI tracking and it’s an incremental transform.

When the retention runs, all the downstream datasets have their previous transactions deleted, meaning that historic data is not kept in my KPI dataset.

Can I make this workflow work in any way?

I wouldn’t want to have to set up plain retention policies on every dataset because whoever creates a new dataset is bound to forget to set a retention policy to remove the sensitive data.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-07-10T13:05:33.440Z updated=2024-07-10T13:05:33.440Z -->

You can create [policy overrides](https://www.palantir.com/docs/foundry/data-lifetime/policy-overrides/) to accomplish what you’re describing:

> In certain scenarios, you may want to stop the inheritance of deletion dates from upstream transactions and retain downstream data for longer periods. You may require this if, for example, successful aggregations or minimizations render datasets exempt from deletion requirements. For these use cases, Data Lifetime includes **policy overrides**. A policy override is a policy with the unique attribute of breaking the inheritance of deletion dates from upstream transactions.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-07-15T13:34:56.143Z updated=2024-07-15T13:34:56.143Z -->

Thank you, this is exactly what I was looking for.

I hadn’t been able to find it before seeing your reply, but after reading the docs you linked, it looks like the option is on the dataset where I want the chain to break. Thanks!
