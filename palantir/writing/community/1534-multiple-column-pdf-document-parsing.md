---
title: "Multiple Column PDF Document Parsing"
source_url: "https://community.palantir.com/t/1534"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-10-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "d61c5afdb14417e63f763273e364111375b2c6966c0aaa1cc5711e738d62d753"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Multiple Column PDF Document Parsing

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-10-14T16:22:00.493Z updated=2025-01-15T19:27:10.906Z -->

I have a media set which contains many documents. The documents are a mix of scientific papers, theses etc. Each document might have 1 or many columns of text. They also have images / charts (i can skip processing those for now). Does anyone have any suggestions on how to extract the document text, keeping the relevant text together?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-10-16T00:06:57.320Z updated=2024-10-16T00:06:57.320Z -->

My first thought is that if the double column text extraction captures the white space, one could run a split string on the output and then pair the even entries and the odd entries to sort it back into the proper format. This depends on whether or not OCR picks up the whitespace as spaces or not though.
