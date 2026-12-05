---
title: "Does workshop Markdown widget support rendering images in base64?"
source_url: "https://community.palantir.com/t/151"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "7399ed3c96404b53872b6c3f2df31b92def97f5a425baad513f05d603bad7597"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Does workshop Markdown widget support rendering images in base64?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-24T07:57:23.409Z updated=2024-04-24T07:58:33.093Z -->

I tried using the syntax to render an image as follows:

```
![<alt_text>](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAABy8AAANECAYAAAAJx2MrAAABYmlDQ1BJQ0MgUHJvZmlsZQAAKJFtkLFKw1AUhv9opKIVKoqDiGQRFarU...)

```

Testing the Markdown in Visual Code with Preview, the image renders correctly but in Workshop it seems the image source is not added in the HTML:

```
<img src alt="image">

```

Using a URL that links to an actual image, works. So it seems that the base64 style URL the only one that causes issues.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-04-24T08:05:21.305Z updated=2024-04-24T08:05:21.305Z -->

In case only the image is required to be rendered, the Media Preview widget can be used instead, with the Media URL setting supporting base64 encoding.
