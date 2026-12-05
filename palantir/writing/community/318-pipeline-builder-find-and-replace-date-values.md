---
title: "Pipeline Builder - find and replace date values"
source_url: "https://community.palantir.com/t/318"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-03"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "821c5011386455be00fbb5579a5b164c88630061112cddc3f42a645b56d43708"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 5 regular posts); usernames omitted."
---
# Pipeline Builder - find and replace date values

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-03T19:08:01.791Z updated=2024-06-03T19:08:01.791Z -->

What’s the best way to perform a find and replace on a date column using Pipeline Builder?

- Replacing all instances of a date value with null

- Replacing one specific date value with another

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-03T19:21:57.026Z updated=2024-06-03T19:21:57.026Z -->

Hi Daniel,

An easy way that you can accomplish this is to use the Cast board to convert the date to a string.

To replace a date with another Date: you can then Regex replace the date string with the new date. And then you can Cast this string back to a Date.

To replace with null: You can Regex replace the date with an empty string, nullify empty strings for that column, and then cast back to a date.

Note that there may be other methods to do this, but this was the best that I could find!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-03T19:23:47.175Z updated=2024-06-03T19:23:47.175Z -->

Here is an example:

[![Screenshot 2024-06-03 at 3.22.33 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/be64450aa614c0fc0aef1e44e97f9b109502fcf9_2_690x407.png)Screenshot 2024-06-03 at 3.22.33 PM2058×1216 199 KB](https://canada1.discourse-cdn.com/palantir/original/1X/be64450aa614c0fc0aef1e44e97f9b109502fcf9.png)

[![Screenshot 2024-06-03 at 3.23.24 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/8b19298b9aa781c0883c80d24df4bfad0a19a26c_2_600x500.png)Screenshot 2024-06-03 at 3.23.24 PM2086×1738 383 KB](https://canada1.discourse-cdn.com/palantir/original/1X/8b19298b9aa781c0883c80d24df4bfad0a19a26c.png)

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-03T19:50:38.349Z updated=2024-06-03T19:50:38.349Z -->

Thanks Rahul! That does some like the best method available

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-06-05T15:05:37.313Z updated=2024-06-05T15:05:37.313Z -->

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/67bee93bcbd5567fccf79873b21b2a23fe92ea42_2_690x227.png)image1029×339 21.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/67bee93bcbd5567fccf79873b21b2a23fe92ea42.png)

Map values does exactly what you need.
