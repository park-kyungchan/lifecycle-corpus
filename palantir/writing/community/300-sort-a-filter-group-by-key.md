---
title: "Sort a filter group by key"
source_url: "https://community.palantir.com/t/300"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "629efe8cb69aa71463e6dbf91eadecb004740c91b6451d74773c0e6bfd28ea4a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (6 of 10 regular posts); usernames omitted."
---
# Sort a filter group by key

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-31T16:42:43.209Z updated=2024-05-31T16:42:43.209Z -->

In workshop I have a filter list that has strings like “Feb 2024, April 2024, March 2024 …” is there a way to sort them by a key and not do a string sort?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-31T18:58:01.816Z updated=2024-05-31T18:58:01.816Z -->

Thanks for responding! Yeah both are viable options for sure - I was wondering if I was missing an easy way to do this than having a different property

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-06-01T02:09:28.035Z updated=2024-06-01T02:09:28.035Z -->

You could do this with a TS function or with the new (beta) Python functions, pass your array and return the correctly sorted array as a new variable.

---

<!-- post 6 group=Palantirians admin=False moderator=False created=2024-06-01T05:20:29.105Z updated=2024-06-01T05:20:29.105Z -->

Ah I didn’t understand it was exclusively in the Filter widget.

You could use the Object list widget which supports Function-backed properties to render the derived property by returning a FunctionMap<> in the TS function.

Alternatively, you could write a TS function that returns the ObjectSet as correctly sorted up-front or trigger the sort by some button that fires that function.

But agree the best solution for Filter list widget is to make a new Object property that sorts correctly like you suggested.

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-06-01T18:23:39.539Z updated=2024-06-01T18:23:39.539Z -->

Also I realized in this case using a string concat with strings as “2024-01”, “2024-02” does not work because then the ordering becomes 2024-12 **after** 2024-2

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2024-06-02T14:58:40.308Z updated=2024-06-02T14:58:40.308Z -->

Ah I was missing the leading 0 - many thanks!
