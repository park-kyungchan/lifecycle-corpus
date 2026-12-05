---
title: "Can I add Object Media Preview in footer/header of a Notepad Template?"
source_url: "https://community.palantir.com/t/227"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "ffb1780c4a1b484dc7c9827ffbf744ff176618b5a701d9a0aa7e055b6c7f4bb0"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Can I add Object Media Preview in footer/header of a Notepad Template?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-05-14T08:06:36.969Z updated=2024-05-14T08:06:36.969Z -->

I want to add a dynamic logo (the logo would be passed via an Object’s media property) to the header of a notepad document.

Is there a way to embed a media in the header/footer of a notepad template ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-14T19:57:23.517Z updated=2024-05-14T19:57:23.517Z -->

Hi! Unfortunately you can’t add template content from the header/footer editor at the moment.

However you may accomplish your goal using the following workaround:

1. Create an object media preview widget in the body of the template, wire it up to an object parameter, and select the property of the object that contains the logo.

2. Copy the widget, open the header/footer editor and paste the content in.

3. Publish the template, and try generating the template to ensure that the logo is being created.
