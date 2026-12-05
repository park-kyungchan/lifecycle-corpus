---
title: "How to perform Double division with a \"numeric\" field in Quiver?"
source_url: "https://community.palantir.com/t/191"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "fa9134caca3f9ec6fc7baf78287734b995d7f225067f4b64e1e41ddcdd5058bc"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How to perform Double division with a "numeric" field in Quiver?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-02T16:32:54.101Z updated=2024-05-02T16:32:54.101Z -->

I’m having a transform table, and the objects loaded have a “numeric” field.

I want to compute the proportion for this property.

e.g. let’s assume 3 objects with property 10, 50, 100. Then I want a column to be computed with 0.1, 0.5 and 100.

As I don’t know the “max” boundary, I’m essentially doing @myCol / max(@mycol) but it seems I obtain ones (1) only so the division is an entire integer division ?

How can I compute this column while this being still a double ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-02T17:00:05.477Z updated=2024-05-02T17:00:05.477Z -->

I believe the functions in a transform table numeric formula only apply to one row: It’s designed to take the max across multiple columns, not rows, eg `max(@col1, @col2)`. In your case, `max(@myCol)` just returns `@myCol`, hence the 1.

You could create a distinct numeric aggregation board to compute the max of a given column, and then use the result in the table formula: `@myCol / $maxAggregation`

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-02T17:08:29.984Z updated=2024-05-02T17:08:29.984Z -->

Yes the answer above is correct, the `@col1` syntax refers to the the `col1` value in the same row of the table, while `$card_id` refers to the value of another card in the analysis. Here’s an example of how to achieve the workflow described

[![Screenshot 2024-05-02 at 1.04.15 PM](https://canada1.discourse-cdn.com/palantir/optimized/1X/c1bcefe39f6057193af477567fecbcdbb46baa57_2_690x353.png)Screenshot 2024-05-02 at 1.04.15 PM3260×1670 415 KB](https://canada1.discourse-cdn.com/palantir/original/1X/c1bcefe39f6057193af477567fecbcdbb46baa57.png)
