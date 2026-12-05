---
title: "Order of the source plot for \"Combine time-series\" in derived time series?"
source_url: "https://community.palantir.com/t/6106"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-02-26"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6a063bb2b3dc5ae055bbd5af693d355aff5407cef29693d42accf6cb065d2e31"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Order of the source plot for "Combine time-series" in derived time series?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2026-02-26T20:11:53.869Z updated=2026-02-26T20:11:53.869Z -->

Confirming an intuition suggested by the UI: when configuring a `Combine time-series` card in the derived time-series UI, I can specify multiple source plots, and specify the “first” or “last” to perform an union.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/6/6e765e53cbf6b29963ff16193c5cd22a291e27c5_2_690x225.png)image3068×1002 145 KB](https://canada1.discourse-cdn.com/palantir/original/2X/6/6e765e53cbf6b29963ff16193c5cd22a291e27c5.png)

The order is specified by the order in the right hand side ? So here, the “red” (H) timeseries will take precedence (if present) over the green time-series (I). Correct ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-02-26T22:33:06.483Z updated=2026-02-26T22:33:06.483Z -->

Yes, that’s correct. The red will take precedence with the first operation and green with last.
