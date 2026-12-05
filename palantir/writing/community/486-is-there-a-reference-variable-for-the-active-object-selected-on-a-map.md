---
title: "Is there a reference variable for the active object selected on a map?"
source_url: "https://community.palantir.com/t/486"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-21"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "305cc20453001698f58bc634b0787de8a65a244d004756181f784086c48c3a05"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a reference variable for the active object selected on a map?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-06-21T12:36:29.884Z updated=2024-06-21T12:36:29.884Z -->

I have a number of objects showing up on a map, and I want to achieve the following: upon clicking on an object on the map, I want the object view of the selected object to show up in a different section that I have already configured.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-21T15:52:35.546Z updated=2024-06-21T15:55:31.161Z -->

Hi @user!

Yes, though the answer differs slightly depending on which of the Workshop Map widgets you are using:

---

### Map Application Template widget

Using the Map Application Template widget configuration, under the Interaction section, you will find the “Selected Objects” variable.

[![Screenshot 2024-06-21 at 08.29.24 AM@2x](https://canada1.discourse-cdn.com/palantir/optimized/1X/7f7280cffe4d14d1593d9669ec266fafecf655d0_2_498x500.png)Screenshot 2024-06-21 at 08.29.24 AM@2x768×770 51.9 KB](https://canada1.discourse-cdn.com/palantir/original/1X/7f7280cffe4d14d1593d9669ec266fafecf655d0.png)

## Documentation for this configuration can be found [here](https://www.palantir.com/docs/foundry/map/widget/#configure-the-widget).

### Map widget

The Map widget does not publish a selected object variable, it does however publish a filter, which can be used to construct one.

Under your objects data layer configuration, you will find the “Object Set Selection Filter”. You can create a new variable here, which will then be populated with a filter, which when applied to an object set will filter it down to the selected objects

[![Screenshot 2024-06-21 at 08.39.56 AM@2x](https://canada1.discourse-cdn.com/palantir/original/1X/cfa9a350ba461314a3abbdff829c793bc3d3a205.png)Screenshot 2024-06-21 at 08.39.56 AM@2x658×132 7.46 KB](https://canada1.discourse-cdn.com/palantir/original/1X/cfa9a350ba461314a3abbdff829c793bc3d3a205.png)

[![Screenshot 2024-06-21 at 08.40.03 AM@2x](https://canada1.discourse-cdn.com/palantir/optimized/1X/e882dc20252de57d4f34f55f3a6ca76136f1c167_2_589x500.png)Screenshot 2024-06-21 at 08.40.03 AM@2x644×546 31.4 KB](https://canada1.discourse-cdn.com/palantir/original/1X/e882dc20252de57d4f34f55f3a6ca76136f1c167.png)

[![Screenshot 2024-06-21 at 08.46.09 AM@2x](https://canada1.discourse-cdn.com/palantir/original/1X/5334be2ccf9d0dbf3cbf3225a3dc5f73a6ed24db.png)Screenshot 2024-06-21 at 08.46.09 AM@2x658×210 10.3 KB](https://canada1.discourse-cdn.com/palantir/original/1X/5334be2ccf9d0dbf3cbf3225a3dc5f73a6ed24db.png)

Above, I’ve created a new variable for this filter. Now, I can create a new object set, starting from all the objects of this type, and apply the previous filter, to filter this set down to just the selected object.

[![Screenshot 2024-06-21 at 08.46.38 AM@2x](https://canada1.discourse-cdn.com/palantir/optimized/1X/746ee9413ba781b16cdb91a804494c8d7d6b059e_2_629x500.png)Screenshot 2024-06-21 at 08.46.38 AM@2x1978×1570 396 KB](https://canada1.discourse-cdn.com/palantir/original/1X/746ee9413ba781b16cdb91a804494c8d7d6b059e.png)

Documentation for this configuration can be found [here](https://www.palantir.com/docs/foundry/workshop/widgets-map/#configure-selection-visibility-and-events);
