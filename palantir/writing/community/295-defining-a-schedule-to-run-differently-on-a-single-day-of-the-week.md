---
title: "Defining a schedule to run differently on a single day of the week"
source_url: "https://community.palantir.com/t/295"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "16e367f9b8ecfd2bff55b5d3820cd56a6c9f4d8af41c3fb8575a1c2bf1dddfcc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Defining a schedule to run differently on a single day of the week

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T15:31:54.919Z updated=2024-05-31T15:31:54.919Z -->

I’m trying to setup a schedule on a transform/dataset that ingests data into Foundry via calling an external API on a daily basis. This is expected to run at 11pm ET every day.

However, the API server will be undergoing maintenance at that time on Saturday, so I want to set it to run earlier (5pm ET).

Can I do this using a single schedule?

(Tagging as data health, but ideally we have a new tag for pipeline schedules?)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-31T15:40:40.076Z updated=2024-05-31T15:40:40.076Z -->

Hi Sharan,

I believe there is a `scheduler` community tag you can use.

And I think the best way to accomplish this is to configure the schedule’s trigger to be an OR of two separate cron schedules.  The first cron schedule would run Sunday-Friday at 11 PM ET, and the second cron schedule would run only Saturdays at 5 PM ET.  Please see [the Foundry platform documentation](https://www.palantir.com/docs/foundry/building-pipelines/create-schedule/#when-to-build) for more information regarding supported scheduler triggers.

> Blockquote
