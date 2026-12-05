---
title: "KNN join with conditions"
source_url: "https://community.palantir.com/t/2780"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "534de178e2593ee2a925c775eed5374f897a80a0f282ae80e2444dc6f399cfd3"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# KNN join with conditions

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-04T16:12:55.156Z updated=2025-02-04T16:12:55.156Z -->

Is it possible to perform KNN with conditions (gender == gender) which are present in regular joins? Example:

1. Row 1: [name=James, gender=male]

2. Row 2: [name=Andrew, gender=male]

3. Row 3: [name=Ana, gender=female]

4. Row 3: [name=Jasmine, gender=female]

I would like KNN to be done between genders, so that only james and andrew are compared and only ana and jasmine are compared. My temporary fix is to have multiple KNN blocks where the data is already segmented before being passed in but this is not scalable.

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-04T16:16:46.048Z updated=2025-02-04T16:16:46.048Z -->

Hi there! Are you able to create a custom expression for your comparison? You can use a custom expression to compare equality of columns, and then return distance results if the column matches.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f6655853a7908bf60b23a235ca4a356d2c5a3f1e_2_690x272.png)image1978×780 36.4 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f6655853a7908bf60b23a235ca4a356d2c5a3f1e.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3c959ea589c965e11514127047d907d5d3a42fdd_2_690x492.png)image2160×1542 217 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3c959ea589c965e11514127047d907d5d3a42fdd.png)
