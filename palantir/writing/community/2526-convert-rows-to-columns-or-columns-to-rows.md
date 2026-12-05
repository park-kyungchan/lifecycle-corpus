---
title: "Convert Rows to Columns (or Columns to Rows)"
source_url: "https://community.palantir.com/t/2526"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-01-13"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ff2f46b936cf3abb7335e6b33b2adb0d9489b24974720d2d2f0d553625e3d14e"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# Convert Rows to Columns (or Columns to Rows)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-01-13T17:53:05.664Z updated=2025-01-13T17:54:39.622Z -->

I have input data which is formatted as a wide csv. Which is where the data’s keys are in the first row, and subsequent rows have values to that key.

Most of pipeline builder uses long csv format, where the primary key is the first column, not the first row.

Example input

1, 2, 3, 4, 5

1, 4, 9, 16, 25

I need this data flipped so that it looks like this

1, 1

2, 4

3, 9

4, 16

5, 25

What operation in pipeline builder will allow me to get the flipped data so that I can do proper pipeline builder operations on the data.

Do I need to write a code repo function?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-01-13T19:54:48.551Z updated=2025-01-13T19:54:48.551Z -->

That looks like it will work thank you!

I was worried that unpivot was not correct as the new “value” column was putting both the rows into one

(notional data)

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/4/468736e822964aaea84df0b0923ba3bac31e95a1.png)image666×372 29.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/468736e822964aaea84df0b0923ba3bac31e95a1.png)

But I was able to remove and fix the input data!

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/1/1750f8bb98234356339b2033b109176ed666c308_2_690x377.png)image908×497 39.6 KB](https://canada1.discourse-cdn.com/palantir/original/2X/1/1750f8bb98234356339b2033b109176ed666c308.png)

Thank you so much!!!
