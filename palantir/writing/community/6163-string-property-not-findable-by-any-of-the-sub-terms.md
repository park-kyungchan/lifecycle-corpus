---
title: "String property not findable by any of the sub-terms"
source_url: "https://community.palantir.com/t/6163"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-03-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "9d4494db5a2ee1dc7eaa3d4bd1d15df96cf1505fa5b2d8fdefc0a0ea31d6b10b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# String property not findable by any of the sub-terms

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-03-09T15:00:05.325Z updated=2026-03-09T15:00:05.325Z -->

I have objects with a string property (my-string) in the format of `term1.term2:term3`. I was expecting to be able to find these objects in Object Explorer (and in Workshop filters) by searching for any of these sub-terms (`term1`, `term2`, or `term3`), but that does not seem to be the case. How do I fix this?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2026-03-09T15:02:36.299Z updated=2026-03-09T15:02:36.299Z -->

By default, the period `.` and colon `:` are not used for splitting up search terms, so the string `term1.term2:term3` is only findable if you search for the whole string. But there are ways to make this string property findable by the sub-terms.

1. Add the sub-terms to another property but separate them by a character that splits up terms, like dash `-`. Hence, you add the string of `term1-term2-term3 ` to another string property on the same object-type.  Now a search for any of the search sub-terms (`term1`, `term2` or `term3`) will find your object. To create the new property on your object-type do something like this: `df = df.withColumn("my_string_search", F.regexp_replace(F.col("my_string"), '[.:]', '-'))`

2. In the Ontology Management App, you can change the analyzer used for your original string property.  If you change it from `Standard` to `Simple` (see screenshot below) it means that both period `.` and colon `:` are now also used to split search terms. So a search for any of the search sub-terms (`term1`, `term2` or `term3`) will find your object.

Happy searching.

[![image](https://canada1.discourse-cdn.com/palantir/original/2X/4/43408651d03a20a55d1089d84c294899a14e8125.png)image274×426 27.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/4/43408651d03a20a55d1089d84c294899a14e8125.png)
