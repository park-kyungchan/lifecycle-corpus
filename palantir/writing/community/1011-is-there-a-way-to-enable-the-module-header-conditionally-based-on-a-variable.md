---
title: "Is there a way to enable the module header conditionally based on a variable?"
source_url: "https://community.palantir.com/t/1011"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-08-12"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "03a2e5e17d9765d509f03bd0ba36e40f061e879dce563f03560ef1c9ef143370"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is there a way to enable the module header conditionally based on a variable?

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2024-08-12T23:47:23.476Z updated=2024-08-12T23:47:23.476Z -->

I’m deploying a Workshop module via Marketplace and would like to use installation parameters to conditionally show a slim module header when a user is in the DEV or TEST namespaces/environments, and hide it entirely when in PROD.

I’d also like to be able to use a string variable to set a custom background color for the header (blue in DEV and orange in TEST).

I see conditional visibility isn’t available for the module header by default - are there any workarounds to potentially achieve this? (there are a number of embedded modules and pages, so I’d ideally like to not have to create a section in each of the pages to achieve this outcome)

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2024-10-04T19:33:56.291Z updated=2024-10-04T19:33:56.291Z -->

There isn’t a great way to do this.  The workaround here is to use a toolbar section as a module header.

The toolbar section supports conditional visibility and can hold the same widgets and have the same formatting as the module header.
