---
title: "Are there interactive checkboxes I can use in widgets or potentially action forms?"
source_url: "https://community.palantir.com/t/988"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-09"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "82987e8a7f7b592bb4a0597690a8e3305d8a3487e978deb8fa4a76ffa512d3e7"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Are there interactive checkboxes I can use in widgets or potentially action forms?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-09T23:23:12.151Z updated=2024-08-09T23:23:12.151Z -->

Essentially have booleans that I want to deal with as checkboxes, rather than making end-users select “true” or “false” (or “Yes” or “No” if I set up that constraint) in a dropdown. Is this possible? Was thinking I could store the checkbox value in a variable and then use that variable as a default value for an action… If not, are there any other options I could do so they don’t need to do the dropdown selection?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-08-10T02:43:24.643Z updated=2024-08-10T02:43:24.643Z -->

There is indeed a Checkbox widget that outputs a Boolean variable, which can be used as the default value in an Action form or otherwise referenced in your module logic.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/b/bf2cbcc45960f7fcc0d887cde44770649e39defb_2_456x500.png)image688×754 24.7 KB](https://canada1.discourse-cdn.com/palantir/original/2X/b/bf2cbcc45960f7fcc0d887cde44770649e39defb.png)
