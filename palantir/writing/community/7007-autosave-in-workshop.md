---
title: "Autosave in workshop"
source_url: "https://community.palantir.com/t/7007"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2026-07-24"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "395501377e03a45f3a90ff886dce06d1d0c3463d8580abb37b890ac4cb30502c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 5 regular posts); usernames omitted."
---
# Autosave in workshop

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2026-07-24T22:09:26.170Z updated=2026-07-24T22:09:26.170Z -->

Has anyone found a way to make inputs fields (string selectors, object dropdowns, date pickers, etc.) on an overlay in workshop autosave without the user submitting an action? Any autosave wisdom in general would be appreciated, I am trying to avoid custom widgets

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2026-07-27T02:46:10.449Z updated=2026-07-27T02:46:10.449Z -->

Thanks for the response @user . I think the “on close” is only a trigger for variable changes/overlays, not calling an action. When you say your usual flow is overlay → confirmation → save, is the user clicking submit on an action? Or did you find a way to close out an overlay and have an action submit without any other clicks?

---

<!-- post 4 group=Palantirians admin=False moderator=False created=2026-07-27T03:01:53.357Z updated=2026-07-27T03:01:53.357Z -->

It would also have to submit be any time that a field is changed, since a refresh of the website is not closing an overlay but would require that the fields be autosaved. Let me know if you have any thoughts, thank you! @user
