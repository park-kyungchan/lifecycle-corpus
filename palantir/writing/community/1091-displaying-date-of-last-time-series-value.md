---
title: "Displaying date of last time series value"
source_url: "https://community.palantir.com/t/1091"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "337ef39210ccc45f43ab8a76836e7e09fa61f3b53dfaa11385579fca8d97b5fb"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (1 of 1 regular posts); usernames omitted."
---
# Displaying date of last time series value

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-21T09:20:43.146Z updated=2024-08-21T09:20:43.146Z -->

Hello,

I am working with a time series property in Workshop, and would like to display the last value as well as the timestamp of the last value.

I can very easily fetch the last value of the time series property in Workshop:

[![Screenshot 2024-08-21 at 13.18.05](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/babc96d15cdaec8a3bfeba1c790399ea6d51dc6c_2_393x375.png)Screenshot 2024-08-21 at 13.18.05782×746 28.1 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/babc96d15cdaec8a3bfeba1c790399ea6d51dc6c.png)

However, I can’t figure out how to fetch the *time* of the last point to display alongside my value. Is there a way to do this without resorting to a TypeScript function?

My current workaround looks like this, but it would be great if this was possible directly in Workshop.

```
@Function()
public async lastDataPointTimestamp(metric: Metric): Promise<Timestamp | undefined> {
    return metric.metricValue?.getLastPointV2().then(point => {
        if (point) {
            return Timestamp.fromEpochMilli(point.time.epochSeconds * 1000);
        } else {
            return undefined;
        }
    });
}

```
