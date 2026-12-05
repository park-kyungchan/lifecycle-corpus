---
title: "How can I write a custom bucketing function in a FoO"
source_url: "https://community.palantir.com/t/4090"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "8c7e1366b8eb5f80520e6470f8b9c4eff4a4dacc955c65dd93c1364bc8ac343a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How can I write a custom bucketing function in a FoO

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-06-03T18:44:05.545Z updated=2025-06-05T10:16:17.126Z -->

I want to write a custom bucketing function for a object set aggregation in a typescript function. Does anyone know if there is a way to do this similar to creating a custom aggregation?

https://www.palantir.com/docs/foundry/functions/create-custom-aggregation#create-a-custom-aggregation

In more detail, I want to segment the orders not by a week or day but into buckets of seven days starting at a base date. E.g., for the base date of Jun 3, I want to have buckets of June 3 - June 9, June 10 - June 16, June 17 - June 23, and so on.

The code I currently have is the following and I want to replace `order.date.byWeek()` with the custom bucketing.

```
let ordersPromises = ordersSet.groupBy(orders => orders.country.topValues())
        .segmentBy(orders => orders.date.byWeek())
        .sum(orders => orders.quantity)
        .then((orders) => {
            return ... // Do some stuff on each set of orders
            );
        });

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-06-05T09:00:51.710Z updated=2025-06-05T09:00:51.710Z -->

Hey @user, please could you expand on what you want to achieve? Some pseudo-code would be useful.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-06-05T10:16:48.996Z updated=2025-06-05T10:16:48.996Z -->

@user Thanks for your response. I updated the question with more detail. Let me know if you need more info.
