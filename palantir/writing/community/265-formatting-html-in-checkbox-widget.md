---
title: "Formatting HTML in Checkbox Widget"
source_url: "https://community.palantir.com/t/265"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-23"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "34b3d22f93c8955857bcd5582dc4aa08c6d2bdba0782efb82dfd83cf62410345"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Formatting HTML in Checkbox Widget

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-23T17:06:05.066Z updated=2024-05-23T17:06:05.066Z -->

I have an issue with checkboxes not taking in HTML that would otherwise be properly formatted in an HTML Text widget. I’ve tried some workarounds like incorporating a checkbox input into the HTML widget itself but am unable to access the checked value from it through functions. Is there any way to pass in formatted HTML to checkbox values?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-23T17:34:13.613Z updated=2024-05-23T17:34:13.613Z -->

Found a loose workaround that involves using a checkbox widget and html text widget inside a nested basic container! You can leave the display values for the checkbox empty and just reference it without the displayed text.

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-05-24T14:51:45.510Z updated=2024-05-24T14:52:08.349Z -->

Checkbox (or Radio) labels in Slate can only be plain Strings. The Tooltip Text can contain arbitrary HTML though, so as a workaround one can provide rich description of options available this way.

Also, if the desired formatting for Checkbox or Radio options is applicable to entire labels (say, they should be displayed in bold, in color or with different font-size or text alignment), one can use custom Styles (either for the particular widget or entire Slate app) and apply CSS to elements of “radio-label” class.
