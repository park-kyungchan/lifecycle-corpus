---
title: "Are public Slate applications indexed by search engines?"
source_url: "https://community.palantir.com/t/185"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-05-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "598ebcb6bcc0b3fe8634776b2386141c36b4b1e1560dd6aae592db99b357766c"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Are public Slate applications indexed by search engines?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-05-02T11:15:28.835Z updated=2024-05-02T11:15:28.835Z -->

Hi,

I am planning to create a public Slate application using the [Slate • Upload data for public applications • Palantir](https://www.palantir.com/docs/foundry/slate/public-applications-data-upload/) feature.

Since this page is intended for business use only, I would like to make sure that search engines do not index the page. In the past, I have applied a `noindex` tag to web pages to prevent major search engines crawling them, tag but I couldn’t find this in the source of the public slate.

Please can you confirm whether search engines are able to index the page?

Thanks

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-05-03T09:54:15.131Z updated=2024-05-03T09:54:15.131Z -->

Hi Dan,

Public Slate applications should not be indexed by search engines as they include the `x-robots-Tag: noindex` which instructs crawlers not to index the page.

You can search for '`x-robots-Tag: noindex` online to find more information about this. This is similar to including the `noindex` meta tag.
