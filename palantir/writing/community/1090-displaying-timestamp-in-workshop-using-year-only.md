---
title: "Displaying timestamp in Workshop using year only"
source_url: "https://community.palantir.com/t/1090"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "a3f3a862aef9ca58537e975836434c123fbc1b9fa4fada9371561d112f07fe7a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Displaying timestamp in Workshop using year only

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-21T09:17:33.881Z updated=2024-08-21T09:17:33.881Z -->

Hello,

I would like to display a Timestamp variable in a Workshop metric card with date/time formatting enabled such that only the year is shown. I can almost do this using the “Custom” option under “Date and time formatting”, but it does not actually let me specify a custom format like “yyyy”:

[![Screenshot 2024-08-21 at 13.15.17](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5ce291eb211ffee1799d4bb35905745ca04affc8_2_218x500.png)Screenshot 2024-08-21 at 13.15.17702×1604 94.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5ce291eb211ffee1799d4bb35905745ca04affc8.png)

How can I configure the date and time format so it displays the year only?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-21T14:48:59.628Z updated=2024-08-21T14:48:59.628Z -->

Hi @user, seconding your desire for more configurable date/time displays in workshop. In the meantime, I would author a typescript function that returns the year as a string.

Assuming you are collecting a timestamp property from an object, you can pass in the object to your function and return the year:

```
import { Function } from "@foundry/functions-api";
import { yourObjectApi } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public getYearFromTimestampProperty(yourObject: yourObjectApi): string {
        return yourObject.timestampProperty!.getYear().toString()
    }
}

```

Alternatively, you can pass in the `last value date` variable you’ve defined in Workshop and return the year in the function:

```
import { Function, Timestamp } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getYearFromTimestamp(timestamp: Timestamp): string {
        return timestamp.getYear().toString()
    }
}

```

Then, in the metric card config, select **String** as the “Secondary Metric Value Type”, select your function, and configure the inputs. Hope this helps!
