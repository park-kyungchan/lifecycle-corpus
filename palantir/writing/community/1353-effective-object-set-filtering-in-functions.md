---
title: "Effective object set filtering in functions"
source_url: "https://community.palantir.com/t/1353"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-09-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "dc60b680929b7b66d9e1481468463b2b7ef84e610f2f405c333f55033f01bbaf"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Effective object set filtering in functions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-09-23T21:22:07.983Z updated=2024-09-23T21:23:02.778Z -->

I have an object set with about 2k object. I have an array of key_name (string) & date (LocalDate) object pairs. I want to filter the object set where both the key_name & date are a match (i.e object_type.date === date && object_type.key_name === key_name). what is the best/most efficient way to do this? (the downstream workflow is, i have an array where each element represents an object edit i will need to do, like which values to edit. i need to pass the object, with the values, to an edit helper function).

The key_name & date pairs look like:

```
const dateKeyNameSet = new Set(
                processedDataArray.map(item => `${item.date}-${item.key_name}`)
);
const dateKeyNameArray = Array.from(dateKeyNameSet).map(pair => {
                const [date, key_name] = pair.split('-');
                return { date, key_name };
            });

```

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-09-24T03:47:02.803Z updated=2024-09-24T03:47:18.463Z -->

Hi, is it possible to directly create a string composite key on `object_type` called dateKey and do `object_set.filter(obj=>obj.dateKey.exactMatch(...dateKeyNameSet))` where dateKeyNameSet is the same dateKeyNameSet in your provided code snippet?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-09-24T09:19:11.944Z updated=2024-09-24T09:19:11.944Z -->

To clarify it sounds like you want to, for each `(date, keyName)` tuple in the array, match on all objects that contain that tuple. @user’s suggestion would work, or you can also construct these filters without creating additional properties.

In that case you can create an `OR` filter over each tuple, and an `AND` filter within each tuple.

Something like:

```
// Just declaring a variable, not actually constructing it as I'm not sure
// what types you have/need.
declare const dateKeyNames: Array<{ date: LocalDate, keyName: string }>;

const os = Objects.search().yourObjectType().filter(o => Filters.or(...dateKeyNames.map(({ date, keyName }) => Filters.and(o.dateProperty.exactMatch(date), o.keyProperty.exactMatch(keyName)))));

```
