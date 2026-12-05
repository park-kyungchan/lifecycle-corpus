---
title: "Object List Conditional Formatting (Colors)"
source_url: "https://community.palantir.com/t/1978"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-22"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f4bfefe3cf4a553770a5b6ac6481bb51f76e006b195c65042195ead62d572ef8"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Object List Conditional Formatting (Colors)

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-11-22T15:36:31.003Z updated=2024-11-22T15:38:28.806Z -->

Hi I have an object list and would like to conditionally color entire objects within that list, or at least color in the title. For instance, if the object has “PASS” on a property, I’d like it to be colored green – or at least its title to be green (and if “FAIL” then red). That way end-users can more easily sort through the list visually. Is this possible? If so, how?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-11-22T16:07:32.968Z updated=2024-11-22T16:07:32.968Z -->

We do have conditional formatting on properties, so you can set up a rule that allows the title to be displayed in OMA based on another property.

If you create a workshop module that displays the object set, you will now be able to see the title properly formatted, but only if you explicitly add the title property by its actual name (if you just add the property as “Title” then it won’t work).

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-22T16:19:54.458Z updated=2024-11-22T16:19:54.458Z -->

Thanks @user! I was hoping I could leave the property as Title but still have it conditionally formatted – but that doesn’t appear possible. Just some way to highlight / make it stand out that this is overall a PASS (the problem is we have other properties that are conditionally formatted – other “pass”/“fail” booleans within it that contribute to the overall “pass” status)
