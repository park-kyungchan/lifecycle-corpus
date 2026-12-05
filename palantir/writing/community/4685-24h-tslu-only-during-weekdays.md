---
title: "24h TSLU only during weekdays"
source_url: "https://community.palantir.com/t/4685"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-08-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "3ae887ac621bb340418d9a6b4c5ed579d5b6fc4136a1cca7b7cfee6a67aa4099"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# 24h TSLU only during weekdays

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-08-04T12:25:50.717Z updated=2025-08-04T12:26:05.648Z -->

How can I create a data health check for time since last update (TSLU) which does not take weekends into account.

Example use case: The data only updates Monday through Friday. During the weekdays the TSLU should be less than 24 hours, but should ignore weekends.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-08-04T13:32:47.387Z updated=2025-08-04T13:32:47.387Z -->

Hi @user,

I believe you can achieve what you would like with a dedicated cron job which only checks the data health check between Monday and Friday. Let me know if that is indeed what you are looking for. You can find more info [here](https://www.palantir.com/docs/foundry/building-pipelines/triggers-reference/#cron-expression)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/4/425887b21fe654f0adda4cd6bab28fbe77152788_2_690x403.png)image962×562 33.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/425887b21fe654f0adda4cd6bab28fbe77152788.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-08-04T13:33:29.172Z updated=2025-08-04T13:33:29.172Z -->

Wonderful! Thanks ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)
