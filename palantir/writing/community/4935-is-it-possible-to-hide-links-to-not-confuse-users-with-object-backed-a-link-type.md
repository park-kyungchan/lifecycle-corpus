---
title: "Is it possible to hide Links to not confuse users with Object backed a Link type?"
source_url: "https://community.palantir.com/t/4935"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-09-02"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "486e8ab8415c68e51a11af627dc78e5961891bec5b0a22eb68ff136147817a6b"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 2 regular posts); usernames omitted."
---
# Is it possible to hide Links to not confuse users with Object backed a Link type?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-09-02T07:31:27.500Z updated=2025-09-02T07:31:53.944Z -->

When using an Object Type to back a Link Type, this requires pre-existing Links that stay and which can confuses users. Is it possible to hide some of those links to avoid cluttering in UIs and keep only the Object backed-Link ?

I have 3 Object Types:

- `OT A`

- `OT B`

- `OT Link`

I want to use `OT Link` to back a link/relation between `OT A` and `OT B`.

I followed https://www.palantir.com/docs/foundry/object-link-types/create-link-type#prerequisites-for-creating-an-object-backed-link-type

So now I have a few relations: the 1-N between `OT-A`/`OT-Link` and `OT-B`/`OT-Link` but also between `OT-A`/`OT-B` thanks to the object-type backed link.

However, in UIs, all relations show up. I would prefer to only show the object-type link type. Is it possible ?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f800133284d99fb5accc501f3dadbb9ab4efbb7b_2_689x368.png)image1181×630 36.5 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f800133284d99fb5accc501f3dadbb9ab4efbb7b.png)

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/e/e7b7ef4054fc2fbdee5cb15ebc1fe180699d7f38_2_600x500.png)image623×519 34.3 KB](https://canada1.discourse-cdn.com/palantir/original/2X/e/e7b7ef4054fc2fbdee5cb15ebc1fe180699d7f38.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-09-04T02:37:11.944Z updated=2025-09-04T02:37:11.944Z -->

Yes, In the **Link type names** section on the link type overview page, you should be able to set the visibility of the link type from each side.
