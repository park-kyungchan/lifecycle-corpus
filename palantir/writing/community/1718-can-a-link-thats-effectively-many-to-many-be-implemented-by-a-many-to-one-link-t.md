---
title: "Can a link that's effectively many-to-many be implemented by a many-to-one link that uses an array of pks to link?"
source_url: "https://community.palantir.com/t/1718"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-31"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2f9d4ec3ced447f75fd0457433c9ca7f59786c84bb02e3023291880a376c7653"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 11 regular posts); usernames omitted."
---
# Can a link that's effectively many-to-many be implemented by a many-to-one link that uses an array of pks to link?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-31T15:05:51.905Z updated=2024-10-31T15:05:51.905Z -->

can a link that’s *effectively* many-to-many be implemented by a many-to-one link that uses an *array* of pks to link? Example: a **Route** has a col that is an array of **Road Segment** pks and links the two objects via many-to-one. One **Road Segment** can have *many* **Routes** bc a road segment can be included in multiple **Routes** . In this view it shoes that one **Route** has only *one* **Road segment** but I assume in reality a **Route** will link to multiple **Road segments** via the pk *array* column. Do I have that right?

[![Screenshot 2024-10-31 at 11.04.43 AM](https://canada1.discourse-cdn.com/palantir/optimized/2X/5/5284ae99cc8aa5f83de438fca3a1a6e3dbaa0025_2_511x499.png)Screenshot 2024-10-31 at 11.04.43 AM890×870 50.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/5/5284ae99cc8aa5f83de438fca3a1a6e3dbaa0025.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-01T01:49:32.835Z updated=2024-11-01T01:49:32.835Z -->

Evidently–the answer is YES. You can use a one-to-many with pk array to create an effective many-to-many link ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=12)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-01T18:01:50.490Z updated=2024-11-01T18:01:50.490Z -->

Note that this link does NOT work as expected in Functions:

Expected at most one linked object. Check if the cardinality of the object in the link should be set to ‘MANY’ instead or if there are erroneous links in the data…

Error Parameters: {

“objectLocator”: “[rid: ri.phonograph2-objects.main.object.ac5b5c51-5f67-4e5e-84aa-b2c6b7642eda, type: salmketb.ngds-route, primaryKey: {"primary_key":"31e8a527-a9b1-43fc-9fba-fa65992e0ea8"}]”,

“relationId”: “salmketb.ngds-road-segment-ngds-route1”,

“relationSide”: “TARGET”,

“actualLength”: “4”

}

SafeError: Expected at most one linked object. Check if the cardinality of the object in the link should be set to ‘MANY’ instead or if there are erroneous links in the data.

at t [as constructor] (FunctionsIsolateRuntimePackage:2:1310795)

at new t (FunctionsIsolateRuntimePackage:2:540085)

at Object.t.expectedOnlySingleLink (FunctionsIsolateRuntimePackage:2:1191649)

at t.DefaultObjectStorageProvider.assertSingleLink (FunctionsIsolateRuntimePackage:2:1187902)

at FunctionsIsolateRuntimePackage:2:1186939

at t.ExternalRequestTracer.sync (FunctionsIsolateRuntimePackage:2:1307252)

at Object.get (FunctionsIsolateRuntimePackage:2:1186761)

at Object.get (FunctionsIsolateRuntimePackage:2:1113674)

at Object.get (FunctionsIsolateRuntimePackage:2:1115556)

at Object.get (FunctionsIsolateRuntimePackage:2:1118956)
