---
title: "Datetime RangeBetween in Pipeline Builder"
source_url: "https://community.palantir.com/t/2494"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-10"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "b72739f7d70339a9b904d45f60ac05a944f63f390c8ffd88497aa92b2eabbdf4"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Datetime RangeBetween in Pipeline Builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-10T14:18:08.985Z updated=2025-01-10T14:18:08.985Z -->

Is this query possible in PB?

> “”"

SELECT *, sum(qty_lost_sales) OVER (

PARTITION BY sku_number

ORDER BY CAST(lookup_date AS timestamp)

RANGE BETWEEN INTERVAL 365 DAYS PRECEDING AND CURRENT ROW

) AS qty_lost_sales_L12M FROM dat_lookup_lost_sales_input

“”"

qty_lost_sales `double`

lookup_date `date`

sku_number `str`

PB>Window>RangeBetween does not seem to allow to order by timestamp types.

Should I try and cast “lookup_date” as Double/Int with epoch time conversion?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-01-10T15:33:52.390Z updated=2025-01-10T15:33:52.390Z -->

Hey! Yeah I would try out casting the lookup_date as a double/int and then ordering. Let us know if you’re still running into issues though

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-13T17:33:17.010Z updated=2025-01-13T17:33:17.010Z -->

> casting the lookup_date as a double/int and then ordering

That worked, thanks.
