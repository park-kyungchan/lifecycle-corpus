---
title: "How can I increase the size limit on data transmittted between Foundry and PowerBI via BI Connector?"
source_url: "https://community.palantir.com/t/496"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "61b60748da00faedb15646b23cfa478924556dfa3dfcac35553d744b6f7b8702"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# How can I increase the size limit on data transmittted between Foundry and PowerBI via BI Connector?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-24T06:25:35.703Z updated=2024-06-24T06:25:35.703Z -->

[Per documentation](https://www.palantir.com/docs/foundry/analytics-connectivity/power-bi-faqs/#is-there-a-size-limit-on-how-much-data-i-can-transmit), I see a limit of 1GB or 1M rows applies to data transmitted from Foundry to PowerBI. It seems this limit can be raised.

`The specific limit threshold is configured by your organization's Foundry administrator. `

How can this limit be raised ? Where in Control Panel do I see it ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-06-24T08:25:53.478Z updated=2024-10-24T06:44:40.675Z -->

There can be no rows limits, if some conditions are met. [See documentation.](https://www.palantir.com/docs/foundry/analytics-connectivity/architecture/#direct-read-engine)
