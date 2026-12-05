---
title: "How to parse an array of structs in streaming pipeline builder"
source_url: "https://community.palantir.com/t/498"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-06-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "2b5161fa7a029af7b350041e1eacbfddc0d86038a56c0db8d43828438ae9d853"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 4 regular posts); usernames omitted."
---
# How to parse an array of structs in streaming pipeline builder

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-06-24T13:58:35.302Z updated=2024-06-24T13:58:35.302Z -->

I have an array of structs field and I want to flatten the column into multiple parallel arrays where each has one struct field. Is this possible in builder (streaming)? Which transform(s) would I use?

See example below.

Input Array[Struct] column:

[

{

“pose_”: {

“orientation_”: {

“w_”: “1”,

“x_”: “0”,

“y_”: “0”,

“z_”: “0”

},

“position_”: {

“x_”: “0”,

“y_”: “10”,

“z_”: “0”

}

}

},

{

“pose_”: {

“orientation_”: {

“w_”: “1”,

“x_”: “0”,

“y_”: “0”,

“z_”: “0”

},

“position_”: {

“x_”: “10”,

“y_”: “20”,

“z_”: “0”

}

}

},

{

“pose_”: {

“orientation_”: {

“w_”: “1”,

“x_”: “0”,

“y_”: “0”,

“z_”: “0”

},

“position_”: {

“x_”: “10”,

“y_”: “50”,

“z_”: “0”

}

}

}

]

Output Array[double] columns:

pose_orientation_w: [1,1,1]

pose_orientation_x: [0,0,0]

pose_orientation_y: [0,0,0]

pose_orientation_z: [0,0,0]

pose_position_x: [0,10,10]

pose_position_y: [10,20,50]

pose_position_z: [0,0,0]

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-06-24T14:27:45.792Z updated=2024-06-24T14:27:45.792Z -->

Hi @user you can use a combination of the “Transform array element” and “Get struct field” expressions:

Notional example:

[![image](https://canada1.discourse-cdn.com/palantir/optimized/1X/ff879d3a8b6aa3da2f83f1409624f73b3df81805_2_690x279.png)image1015×411 31.8 KB](https://canada1.discourse-cdn.com/palantir/original/1X/ff879d3a8b6aa3da2f83f1409624f73b3df81805.png)

You will need to repeat this board several times to extract all of the values you want.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-12-19T22:36:31.979Z updated=2024-12-19T22:36:31.979Z -->

Hey @user! Let’s assume I did not know how many elements would be in the resulting after the first step but they would all have the same schema for the key: value pairs. Is there any way to grab all of those pairs without manually locating them?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2024-12-20T14:13:21.664Z updated=2024-12-20T14:13:21.664Z -->

Hi @user pipeline builder unfortunately does not allow for dynamic column creation, so you would need to know all of the locators in advance
