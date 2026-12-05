---
title: "How can I filter a string array object property in typescript function?"
source_url: "https://community.palantir.com/t/1544"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-15"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6e2d2fd3153eaaa17f98c59288c3c460a14d563c53f1d6082d74e78775c3777c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 4 regular posts); usernames omitted."
---
# How can I filter a string array object property in typescript function?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-15T12:06:37.653Z updated=2024-10-15T12:06:37.653Z -->

I’m working on a typescript function repository, and I’m trying to filter an object set based on values in an String Array property. This property should exactly match all values stored in an array passed as input.

Pseudo-code:

if (input_array) {

obj = obj.filter(obj => Filters.and(…input_array.map(x => obj.stringArrayProperty.exactMatch(x) ))

}

If input_array = [‘abc’, ‘xyz’], I want in output only object where obj.stringArrayProperty = [‘abc’, ‘xyz’].

Unfortunately, it seems that it’s not possible to have an exactMatch on an array. I tried with .contains() method but it doesn’t work as expected since I’d have in output also objects like [‘abc’, ‘xyz’, ‘other’] and it won’t be correct.

Thanks!

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-10-15T13:37:07.494Z updated=2024-10-15T13:37:07.494Z -->

Thanks for your reply, but I don’t think it solves my problem.

I cannot use filter method since I  got this error: "Property ‘filter’ does not exist on type ‘IStringArrayPropertyFilter’ ".

The ‘IStringArrayPropertyFilter’ is the string array ontology object property that needs to be equal to the input array.

In output I want only the objects where stringArrayProperty matches exactly with input array.

If my input array is [“abc”, “xyz”], and my input object is the following:

| ID | stringArrayProperty |
| --- | --- |
| 1 | [“abc”, “xyz”, “1”, “2”] |
| 2 | [“abc”, “xyz”] |
| 3 | [“abc”, “xyz”, “4”] |

I’d like to have in output only the following object:

| ID | stringArrayProperty |
| --- | --- |
| 2 | [“abc”, “xyz”] |

Hope it clarifies the need! Thanks
