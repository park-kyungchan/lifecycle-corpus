---
title: "Possible to get window width of slate doc?"
source_url: "https://community.palantir.com/t/3784"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-05-06"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "565bf6bc2e5b412b9b36650486f218e088b9e97741920ebe811b24df655a1c03"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (4 of 6 regular posts); usernames omitted."
---
# Possible to get window width of slate doc?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-05-06T01:35:11.128Z updated=2025-05-06T01:35:11.128Z -->

I have a slate doc that needs some different behavior depending on the width of the user’s screen in pixels. AIP suggested calling window.innerWidth but that doesn’t seem available.

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2025-05-06T01:48:21.495Z updated=2025-05-06T01:48:21.495Z -->

The dynamic design is no problem, but the requirement for what I’m building is different arrangements of widgets depending on the width of the screen. ie, if it is between 700 and 900 px, do X, etc.

there is a slate event to get a screen resize, but i’m not seeing any way to access what that size is.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2025-05-06T02:03:43.061Z updated=2025-05-06T02:03:43.061Z -->

I feel like I’m close. I added the following css as a test and it DOES respond to changes in width but I can’t figure out the relationship between the width of my actual window and the numbers here…

```
// Custom width styles
/* Default styles for .custom-class */
.custom-class {
  background-color: lightblue;
  color: black;
}

/* Styles for .custom-class when the width is below 500px */
@media (max-width: 300px) {
  .custom-class {
    background-color: lightcoral;
    color: white;
  }
}

/* Styles for .custom-class when the width is above 500px */
@media (min-width: 2432px) {
  .custom-class {
    background-color: lightgreen;
    color: black;
  }
}

```

---

<!-- post 6 group=Palantirians admin=False moderator=True created=2025-05-06T07:17:13.400Z updated=2025-05-06T07:21:19.665Z -->

Indeed CSS is the right track to achieve this:

```
/* Default styles for .custom-class */
.custom-class {
  background-color: lightblue;
  color: black;
}

/* Styles for .custom-class when the width is below 700px */
@media (max-width: 700px) {
  .custom-class {
    background-color: red;
    color: white;
  }
}

/* Styles for .custom-class when the width is between 701px and 1024px */
@media (min-width: 701px) and (max-width: 1024px) {
  .custom-class {
    background-color: yellow;
    color: black;
  }
}

/* Styles for .custom-class when the width is above 1024px */
@media (min-width: 1025px) {
  .custom-class {
    background-color: green;
    color: black;
  }
}

```

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/a/a6cf3fac9f4c28471b532727e9a0c429cf97a134_2_690x224.png)image1273×414 12.9 KB](https://canada1.discourse-cdn.com/palantir/original/2X/a/a6cf3fac9f4c28471b532727e9a0c429cf97a134.png)
