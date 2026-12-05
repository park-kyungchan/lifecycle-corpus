---
title: "How do I edit properties shown on a puck in the scheduler gantt chart?"
source_url: "https://community.palantir.com/t/468"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-20"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "94ea85002c9e8786c7154c3dc3f980c71437be0cc9a0387073d7a345a69122c5"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# How do I edit properties shown on a puck in the scheduler gantt chart?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-20T08:35:38.595Z updated=2024-06-20T08:36:28.268Z -->

Hi community,

How do I edit the properties shown on a card in the scheduling gantt chart widget?

[https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/): Docs tell me “Builders can also add properties they would like displayed.”, but I am unable to find this in the config menu.

Thanks a lot

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-21T13:54:55.115Z updated=2024-06-21T13:54:55.115Z -->

Hi @user!

Which properties appear on the hover card is handled in Ontology Manager Application (OMA). The widget will display the schedule object type’s “prominent” properties.

To add a property to the hover card:

1. Navigate to your schedule Object Type in OMA

2. Open the Properties menu. This will give you a table with the Object Type’s properties

3. Change the value in the Visibility column to “Prominent”

4. Save

[![Screenshot 2024-06-21 at 9.53.00 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/e1c08520f2dabb82f80bc04e3d4faae3aa3f6871_2_690x260.png)Screenshot 2024-06-21 at 9.53.00 AM2948×1114 350 KB](https://canada1.discourse-cdn.com/palantir/original/1X/e1c08520f2dabb82f80bc04e3d4faae3aa3f6871.png)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-06-21T14:51:45.159Z updated=2024-06-21T14:52:03.414Z -->

If you are looking configure properties on the pucks/tiles within the widget, this is handled in schedule object/puck layers in the widget config panel.

The widget defaults to displaying the title property on your schedule object type. You may choose a different property by selecting the “Self-Identified” option in the “Identification Config” section.

We are targeting changes to this functionality which will allow you to select more than 1 property as well as choose linked and/or function backed properties.

[![Screenshot 2024-06-21 at 9.43.27 AM](https://canada1.discourse-cdn.com/palantir/optimized/1X/f758ebeb19e18abc66f4dba23876b83e43562662_2_210x500.png)Screenshot 2024-06-21 at 9.43.27 AM558×1324 56.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/f758ebeb19e18abc66f4dba23876b83e43562662.png)
