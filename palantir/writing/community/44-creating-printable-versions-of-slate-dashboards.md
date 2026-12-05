---
title: "Creating Printable Versions of Slate Dashboards"
source_url: "https://community.palantir.com/t/44"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-03-08"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "f9f28d3143a155e1794b0fc4cf52b914e9cc6abf8c3a9e4f0f644f4772ac7b4b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Creating Printable Versions of Slate Dashboards

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-03-08T15:26:15.838Z updated=2024-03-08T15:26:15.838Z -->

Is it possible to print Slate dashboards for offline use?

Since Slate documents are not print-friendly by default and require different styling for print media, could anyone share effective methods for generating a printable version of a Slate dashboard?

This includes considerations for concealing interactive elements (e.g., sliders, search fields), incorporating classification watermarks, and repositioning logos for the printed format.

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-03-08T15:27:16.179Z updated=2024-03-08T15:27:16.179Z -->

To ensure optimal print styles for web pages, incorporate the following CSS within your style sheets:

```
@media print {
  /* CSS rules for print */
}

```

This directive specifies styles for print media. Key considerations include:

- Set background to white.

- Remove box shadows from containers to avoid print artifacts.

- Hide UI controls by setting `display: none;` on specific IDs or classes (e.g., `.sl-toggle { display: none; }`).

- Apply `overflow: visible;` to scrolling containers and adjust positioning if necessary.

- Use `page-break-before: always;` or `page-break-after: always;` to control pagination.

For a live preview of print styles in Chrome, utilize the “Emulate Print Media” feature in the developer tools.
